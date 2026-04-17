import networkx as nx

class MemoryGraph:
    def __init__(self):
        self.graph = nx.DiGraph()
        
    def add_character(self, name: str, props: dict = None):
        if not props:
            props = {}
        self.graph.add_node(name, **props)
        
    def add_relation(self, source: str, target: str, relation_type: str, weight: float = 1.0):
        self.graph.add_edge(source, target, relation=relation_type, weight=weight)
        
    def get_relationship(self, source: str, target: str):
        if self.graph.has_edge(source, target):
            return self.graph[source][target]
        return None
        
    def get_context_summary(self) -> dict:
        summary = {}
        for source, target, data in self.graph.edges(data=True):
            if source not in summary:
                summary[source] = []
            relation = data.get('relation', 'knows')
            target_role = self.graph.nodes[target].get('role', '')
            summary[source].append(f"({relation}) -> {target} [{target_role}]")
            
        return {
            "nodes": dict(self.graph.nodes(data=True)),
            "edges": summary
        }
