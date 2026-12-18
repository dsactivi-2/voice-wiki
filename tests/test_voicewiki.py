from tools import voicewiki


def test_neighbors_sorted_by_weight_desc() -> None:
    graph = voicewiki.load_graph()
    neighbors = voicewiki.neighbors(graph, "voice-agent-latency-budget")
    assert neighbors
    weights = [w for _, w in neighbors]
    assert weights == sorted(weights, reverse=True)
    assert "turn-taking-barge-in" in {nid for nid, _ in neighbors}


def test_neighbors_unknown_id_is_empty() -> None:
    graph = voicewiki.load_graph()
    assert voicewiki.neighbors(graph, "does-not-exist") == []


def test_nodes_by_id_matches_node_count() -> None:
    graph = voicewiki.load_graph()
    assert len(voicewiki.nodes_by_id(graph)) == len(graph["nodes"])
