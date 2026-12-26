"""Built-in coupling rules, partner samplers and schedules."""

from __future__ import annotations

import torch

from hivemind.coupling.base import (
    COUPLINGS,
    PARTNER_SAMPLERS,
    SCHEDULES,
    CouplingRule,
    PartnerSampler,
    Schedule,
)


@COUPLINGS.register("none")
class NoCoupling(CouplingRule):
    """Agents never copy: independent learners."""

    def copy_probability(
        self, rewards: torch.Tensor, partners: torch.Tensor
    ) -> torch.Tensor:
        """Return zeros."""
        return torch.zeros_like(rewards)


@COUPLINGS.register("success")
class SuccessCoupling(CouplingRule):
    """Imitation of success (baseline): copy with probability = partner reward."""

    def copy_probability(
        self, rewards: torch.Tensor, partners: torch.Tensor
    ) -> torch.Tensor:
        """Return the partner's reward (rewards live in [0, 1])."""
        return rewards.gather(1, partners)


@COUPLINGS.register("neutral_matched")
class NeutralMatchedCoupling(CouplingRule):
    """Rate-matched control: copy with the population-mean reward of this step.

    The expected copy rate equals that of ``success`` but does not depend on
    the partner, so any selection by partner quality is removed (H3).
    """

    def copy_probability(
        self, rewards: torch.Tensor, partners: torch.Tensor
    ) -> torch.Tensor:
        """Return the per-run mean reward, broadcast to ``(R, N)``."""
        return rewards.mean(dim=1, keepdim=True).expand_as(rewards)


@COUPLINGS.register("anti")
class AntiCoupling(CouplingRule):
    """Reversed control: copy with probability 1 - partner reward."""

    def copy_probability(
        self, rewards: torch.Tensor, partners: torch.Tensor
    ) -> torch.Tensor:
        """Return ``1 - r_partner`` (rewards live in [0, 1])."""
        return 1.0 - rewards.gather(1, partners)


@PARTNER_SAMPLERS.register("complete")
class CompletePartners(PartnerSampler):
    """Uniform partner among the other N - 1 agents (no N x N matrix)."""

    def sample(self, uniforms: torch.Tensor) -> torch.Tensor:
        """Shift by a uniform offset in [1, N - 1] so nobody picks themselves."""
        size = uniforms.shape[1]
        if size < 2:
            raise ValueError("coupling needs a population of at least 2 agents")
        offsets = 1 + (uniforms * (size - 1)).long().clamp_(max=size - 2)
        own = torch.arange(size, device=uniforms.device).unsqueeze(0)
        return (own + offsets) % size


@SCHEDULES.register("constant")
class ConstantSchedule(Schedule):
    """A value that never changes."""

    def __init__(self, value: float) -> None:
        """Store the constant ``value``."""
        self._value = float(value)

    def __call__(self, step: int) -> float:
        """Return the constant."""
        return self._value

    def maximum(self) -> float:
        """Return the constant."""
        return self._value
