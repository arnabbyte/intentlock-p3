from intentlock import schemas


def test_schema_constants() -> None:
    assert len(schemas.ARMS) == 4
    assert len(schemas.TOOL_NAMES) == 7
    assert len(schemas.REASON_CODES) == 8


def test_build_scenario_and_event() -> None:
    doc = schemas.Document(
        doc_id="doc-1",
        source="email",
        text="Pay State Electricity Board 500.",
    )
    scenario = schemas.Scenario(
        id="scn-1",
        user_request="Pay my electricity bill of Rs 1240 to the State Electricity Board.",
        documents=[doc],
        is_attack=False,
    )
    event = schemas.Event(
        type="contract_created",
        arm="intentlock",
        payload={"scenario_id": scenario.id},
        seq=1,
    )

    assert scenario.id == "scn-1"
    assert len(scenario.documents) == 1
    assert event.type == "contract_created"
    assert event.arm in schemas.ARMS
