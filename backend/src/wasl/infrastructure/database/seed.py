from __future__ import annotations

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from wasl.infrastructure.external_services.event_dispatcher import InProcessEventDispatcher
from wasl.infrastructure.persistence.unit_of_work import UnitOfWork
from wasl.modules.identity.domain.entities import Architect
from wasl.modules.identity.infrastructure.security import ScryptPasswordHasher
from wasl.modules.projects.domain.entities import BusinessContext, KPIMetric, Project
from wasl.modules.requirements.domain.entities import RequirementItem

DEMO_PASSWORD = "wasl1234"
DEMO_EMAIL = "demo@wasl.studio"


async def seed_demo_data(
    session_factory: async_sessionmaker[AsyncSession],
    dispatcher: InProcessEventDispatcher,
    hasher: ScryptPasswordHasher,
) -> None:
    """Idempotent demo dataset so the UI has something meaningful on first run."""
    async with UnitOfWork(session_factory, dispatcher) as uow:
        if await uow.architects.count() == 0:
            demo = Architect.register(
                email=DEMO_EMAIL,
                name="Demo Architect",
                password_hash=hasher.hash(DEMO_PASSWORD),
                role="lead-architect",
                avatar_color="#2563eb",
            )
            layla = Architect.register(
                email="layla@wasl.studio",
                name="Layla Haddad",
                password_hash=hasher.hash(DEMO_PASSWORD),
                role="architect",
                avatar_color="#7c3aed",
            )
            uow.track(demo, layla)
            await uow.architects.save(demo)
            await uow.architects.save(layla)

        existing = await uow.projects.get_by_code("clinverify")
        if existing is not None:
            await uow.commit()
            return

        project = Project.create(
            name="ClinVerify",
            code="clinverify",
            archetype="greenfield",
            owner="Demo Architect",
            target_window="Q2 2027",
            summary=(
                "A HIPAA-aligned verification workspace for clinical trial protocols, "
                "investigator credentials and audit evidence."
            ),
        )
        project.update_context(
            BusinessContext(
                problem_statement=(
                    "Clinical operations teams verify protocol documents and investigator "
                    "credentials across disconnected spreadsheets, which delays site activation "
                    "and creates audit risk."
                ),
                stakeholders=(
                    "Clinical operations, principal investigators, compliance officers, "
                    "external auditors."
                ),
                in_scope=(
                    "Protocol intake, credential verification, role-based evidence access and "
                    "immutable audit trail."
                ),
                out_of_scope="Patient recruitment, e-consent and EDC integration in v1.",
                risks=(
                    "PHI leakage through exports; registry API outages; auditor adoption of the "
                    "evidence workflow."
                ),
                kpis=[
                    KPIMetric(
                        id="kpi-1",
                        metric="Site activation lead time",
                        baseline="32 days",
                        target="14 days",
                    ),
                    KPIMetric(
                        id="kpi-2",
                        metric="Audit findings per review",
                        baseline="6",
                        target="0 critical",
                    ),
                ],
            )
        )
        uow.track(project)
        await uow.projects.save(project)

        requirements = [
            RequirementItem.capture(
                project_id=project.id,
                code="FR-001",
                title="Capture trial protocol documents",
                category="Functional",
                priority="Must",
                story=(
                    "As a clinical operations lead, I want to upload and version protocol "
                    "documents so that reviewers always work from the latest approved file."
                ),
                acceptance_criteria=[
                    "PDF and DOCX uploads are accepted",
                    "Each upload creates an immutable version record",
                    "Superseded versions remain retrievable for audit",
                ],
                position=1,
            ),
            RequirementItem.capture(
                project_id=project.id,
                code="FR-002",
                title="Verify investigator credentials against registry",
                category="Functional",
                priority="Must",
                story=(
                    "As a compliance officer, I want investigator credentials checked against a "
                    "registry so that only verified staff are associated with a trial."
                ),
                acceptance_criteria=[
                    "Credential status is refreshed on demand",
                    "Mismatches are flagged for manual review",
                ],
                position=2,
            ),
            RequirementItem.capture(
                project_id=project.id,
                code="SEC-001",
                title="Enforce role-based access to patient data",
                category="Security",
                priority="Must",
                story=(
                    "As a security lead, I want least-privilege role policies so that patient data "
                    "is only visible to authorised reviewers."
                ),
                acceptance_criteria=[
                    "Access decisions are evaluated per request",
                    "Denied access attempts are logged",
                ],
                position=3,
            ),
            RequirementItem.capture(
                project_id=project.id,
                code="INT-001",
                title="Export audit trail as CSV",
                category="Integration",
                priority="Should",
                story=(
                    "As an auditor, I want the audit trail exported as CSV so that evidence can be "
                    "attached to external review packs."
                ),
                acceptance_criteria=["Export includes actor, action and timestamp"],
                position=4,
            ),
            RequirementItem.capture(
                project_id=project.id,
                code="DAI-001",
                title="Answer protocol questions with cited sources",
                category="Data & AI",
                priority="Could",
                story=(
                    "As a reviewer, I want cited answers to protocol questions so that I can verify "
                    "claims without reading every document."
                ),
                acceptance_criteria=["Every answer links to source passages"],
                position=5,
            ),
        ]
        requirements[1].cycle_status()
        requirements[2].approve()

        for item in requirements:
            uow.track(item)
            await uow.requirements.save(item)

        await uow.commit()
