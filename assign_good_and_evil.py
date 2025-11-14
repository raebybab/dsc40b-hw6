def assign_good_and_evil(graph):
    labels = {}
    opposite = {'good': 'evil', 'evil': 'good'}

    for node in graph.nodes():
        if node not in labels:
            labels[node] = 'good'
            queue = [node]

            while queue:
                u = queue.pop(0)
                for v in graph.neighbors(u):
                    if v not in labels:
                        labels[v] = opposite[labels[u]]
                        queue.append(v)
                    else:
                        if labels[v] == labels[u]:
                            return None

    return labels