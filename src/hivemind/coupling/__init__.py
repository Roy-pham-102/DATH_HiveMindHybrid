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
    AntiCoupling,
    CompletePartners,
    ConstantSchedule,
    ExpDecaySchedule,
    FermiEMACoupling,
    NeutralMatchedCoupling,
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
    "NeutralMatchedCoupling",
    "AntiCoupling",
    "ExpDecaySchedule",
    "FermiEMACoupling",
    "NoCoupling",
    "SuccessCoupling",
]
