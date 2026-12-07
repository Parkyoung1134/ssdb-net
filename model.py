"""Four-band super-resolution network with residual and spectral branches."""

import torch
from torch import nn
from torch.nn import functional as F


class ResBlock(nn.Module):
    def __init__(self, channels: int):
        super().__init__()
        self.layers = nn.Sequential(
            nn.Conv2d(channels, channels, 3, padding=1),
            nn.ReLU(inplace=True),
            nn.Conv2d(channels, channels, 3, padding=1),
        )

    def forward(self, features: torch.Tensor) -> torch.Tensor:
        return features + self.layers(features)


class SpecBlock(nn.Module):
    def __init__(self, channels: int):
        super().__init__()
        self.layers = nn.Sequential(
            nn.Conv2d(channels, channels, 3, padding=1),
            nn.ReLU(inplace=True),
            nn.Conv2d(channels, channels, 1),
        )
        self.attention = nn.Sequential(
            nn.AdaptiveAvgPool2d(1),
            nn.Conv2d(channels, channels // 4, 1),
            nn.ReLU(inplace=True),
            nn.Conv2d(channels // 4, channels, 1),
            nn.Sigmoid(),
        )

    def forward(self, features: torch.Tensor) -> torch.Tensor:
        residual = self.layers(features)
        return features + residual * self.attention(residual)


class CrossGate(nn.Module):
    def __init__(self, channels: int):
        super().__init__()
        self.to_spectral = nn.Conv2d(channels, channels, 1)
        self.to_spatial = nn.Conv2d(channels, channels, 1)
        nn.init.constant_(self.to_spectral.bias, 2.0)
        nn.init.constant_(self.to_spatial.bias, 2.0)

    def forward(self, spatial: torch.Tensor, spectral: torch.Tensor):
        next_spectral = spectral * self.to_spectral(spatial).sigmoid()
        next_spatial = spatial * self.to_spatial(spectral).sigmoid()
        return next_spatial, next_spectral


class SSDBNet(nn.Module):
    """Residual and spectral branches with direct residual output."""

    def __init__(self, channels: int = 192):
        super().__init__()
        if channels < 4 or channels % 4:
            raise ValueError("channels must be a multiple of four")
        self.shallow = nn.Conv2d(4, channels, 3, padding=1)
        self.shared = nn.Sequential(*(ResBlock(channels) for _ in range(8)))
        self.spatial = nn.ModuleList(
            nn.Sequential(ResBlock(channels), ResBlock(channels)) for _ in range(2)
        )
        self.spectral = nn.ModuleList(
            nn.Sequential(SpecBlock(channels), SpecBlock(channels)) for _ in range(2)
        )
        self.gates = nn.ModuleList(CrossGate(channels) for _ in range(2))
        self.fusion = nn.Conv2d(2 * channels, channels, 1)
        self.upsample = nn.Sequential(
            nn.Conv2d(channels, 4 * channels, 3, padding=1),
            nn.PixelShuffle(2),
            nn.Conv2d(channels, 4 * channels, 3, padding=1),
            nn.PixelShuffle(2),
        )
        self.output = nn.Conv2d(channels, 4, 3, padding=1)
        nn.init.zeros_(self.output.weight)
        nn.init.zeros_(self.output.bias)

    def forward(self, low_resolution: torch.Tensor) -> torch.Tensor:
        reference = F.interpolate(
            low_resolution.float(), scale_factor=4, mode="bicubic", align_corners=False
        )
        shallow = self.shallow(low_resolution)
        features = self.shared(shallow)
        spatial = spectral = features
        for spatial_blocks, spectral_blocks, gate in zip(
            self.spatial, self.spectral, self.gates
        ):
            spatial = spatial_blocks(spatial)
            spectral = spectral_blocks(spectral)
            spatial, spectral = gate(spatial, spectral)
        features = self.fusion(torch.cat((spatial, spectral), dim=1)) + shallow
        return reference + self.output(self.upsample(features)).float()


def sam_loss(prediction: torch.Tensor, target: torch.Tensor) -> torch.Tensor:
    prediction, target = prediction.float(), target.float()
    cosine = (prediction * target).sum(dim=1) / (
        prediction.norm(dim=1) * target.norm(dim=1) + 1e-8
    )
    return cosine.clamp(-1 + 1e-6, 1 - 1e-6).acos().mean()
