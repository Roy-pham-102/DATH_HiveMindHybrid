"""Imitation coupling between agents."""

from hivemind.coupling.base import (
    COUPLINGS,
    PARTNER_SAMPLERS,
    SCHEDULES,
    CouplingRule,
    PartnerSampler,
    Schedule,
)
from hivemind.coupling.rules import (
    CompletePartners,
    ConstantSchedule,
    NoCoupling,
    SuccessCoupling,
)

__all__ = [
    "COUPLINGS",
    "PARTNER_SAMPLERS",
    "SCHEDULES",
    "CouplingRule",
    "PartnerSampler",
    "Schedule",
    "CompletePartners",
    "ConstantSchedule",
    "NoCoupling",
    "SuccessCoupling",
]
