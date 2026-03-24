import networkx as nx
import matplotlib.pyplot as plt

def build_graph(phone, results):
    G = nx.Graph()

    G.add_node(phone)

    for r in results:
        for name in r["entities"]["names"]:
            G.add_edge(phone, name)
        for email in r["entities"]["emails"]:
            G.add_edge(phone, email)
        for user in r["entities"]["usernames"]:
            G.add_edge(phone, user)

    nx.draw(G, with_labels=True, node_size=2000, font_size=8)
    plt.savefig("output/graph.png")
