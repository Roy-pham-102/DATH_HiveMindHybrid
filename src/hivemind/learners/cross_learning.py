"""Cross Learning (Borgers & Sarin): pi += alpha * r * (e_a - pi)."""

from __future__ import annotations

import torch
import torch.nn.functional as functional

from hivemind.learners.base import RL_RULES, RLRule


@RL_RULES.register("cl")
class CrossLearning(RLRule):
    """Reward-weighted move of the policy towards the arm just played."""

    def delta(
        self,
        policies: torch.Tensor,
        arms: torch.Tensor,
        rewards: torch.Tensor,
        alpha: float,
    ) -> torch.Tensor:
        """Return ``alpha * r * (onehot(a) - pi)``."""
        onehot = functional.one_hot(arms, policies.shape[-1]).to(policies.dtype)
        return alpha * rewards.unsqueeze(-1) * (onehot - policies)
