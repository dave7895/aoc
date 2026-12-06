"""
contains code that depends on external network libraries

own graph-related stuff may be found in aoc.data and aoc.algos
"""

import networkx as nx
from pyvis.network import Network

# taken from previous year: https://github.com/davekch/aoc24/blob/main/day24/solver.py

def to_digraph(graph: dict, nodeattrs: dict=None) -> nx.DiGraph:
    """
    graph is expected to be a dict mapping nodes to iterables of connections
    """
    nodeattrs = nodeattrs or {}
    seen_edges = set()
    net = nx.DiGraph()
    for node, connections in graph.items():
        attrs = {"color": "#009900"} | nodeattrs.get(node, {})
        net.add_node(node, label=str(node), **attrs)
        for c in connections:
            net.add_node(c)
            edge = (node, c)
            if edge not in seen_edges:
                net.add_edge(*edge)
                seen_edges.add(edge)
    return net


def draw_network(
    graph: nx.DiGraph,
    output: str,
    height: str="1800px",
    physics: bool=True,
):
    net = Network(directed=True, height=height, bgcolor="#0f0f23", font_color="#009900")
    net.from_nx(graph)
    for edge in net.edges:
        edge["smooth"] = False
    net.toggle_physics(physics)
    net.show_buttons(filter_=["physics"])
    net.save_graph(output)
