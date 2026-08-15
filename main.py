def GetTrafficFromOneNode(AllNodes, CityNode, RootNode):
    def filter_originating_node(node):
        return node != CityNode

    b = list(filter(filter_originating_node, AllNodes[RootNode]))
    print(AllNodes, CityNode, RootNode, b)
    return b


def follow_tree(all_nodes, previous_node, current_node, node_list):
    def filter_originating_node(node):
        return node != previous_node

    def filter_already_checked_node(node):
        return node not in node_list

    all_linked_nodes = all_nodes[current_node]
    with_already_checked_removed = list(filter(filter_already_checked_node, all_linked_nodes))
    with_originating_removed = list(filter(filter_originating_node, with_already_checked_removed))

    node_list.extend(with_originating_removed)

    for node_to_check in with_originating_removed:
        node_list = follow_tree(all_nodes=all_nodes, previous_node=current_node, current_node=node_to_check, node_list=node_list)

    return node_list


def CityTraffic(strArr):
    # for each node, calculate the total combined node value from each side, returning the largest value
    # example
    # ["1:[5]", "4:[5]", "3:[5]", "5:[1,4,3,2]", "2:[5,15,7]", "7:[2,8]", "8:[7,38]", "15:[2]", "38:[8]"]
    # 7:46
    # 1:82,2:53,3:80,4:79,5:70,7:46,8:38,15:68,38:45

    # print(38+8+7+2+15)

    # first, convert the strings into something readable
    # could use a lambda, add later
    CityNodesDetails = {}

    for CityNodeString in strArr:
        CityNode = CityNodeString.split(':')

        ChildNodeList = []

        for node in CityNode[1].strip('[]').split(','):
            ChildNodeList.append(int(node))

        CityNodesDetails[int(CityNode[0])] = ChildNodeList

    print(CityNodesDetails)

    CityNodeTraffic = {}

    # for each node attached, find each node in that direction and add that all together
    for CityNode, RootNodes in CityNodesDetails.items():
        Traffic = []  # For each direction, get the total, then we can take the max later

        # for each rootnode, follow the tree
        for node in RootNodes:
            Traffic.append(follow_tree(all_nodes=CityNodesDetails, previous_node=node, current_node=node, node_list=[]))

        # for RootNode in RootNodes:
        #     AttachedNodes = [RootNode]
        #     NodesToCheck = []
        #
        #     def isnt_already_attached(a):
        #         return a not in AttachedNodes
        #
        #     # for each root node, traverse the tree and get total, ignore the CityNode
        #     NodesToCheck.extend(list(filter(isnt_already_attached,
        #                                     GetTrafficFromOneNode(CityNodesDetails, CityNode, RootNode))))
        #
        #     # while len(NewNodeList) > 0:
        #     for Node in NodesToCheck:
        #         print("Node: ", Node)
        #         AttachedNodes.append(Node)
        #         NewNodeList = GetTrafficFromOneNode(CityNodesDetails, RootNode, Node)
        #
        #     Traffic.append(sum(AttachedNodes))
        #
        #     # while the

        print("Traffic", Traffic)

        # CityNode

        CityNodeTraffic[CityNode] = max(Traffic)  # total of connected nodes

    return CityNodeTraffic


# keep this function call here
print(CityTraffic(["1:[5]", "4:[5]", "3:[5]", "5:[1,4,3,2]", "2:[5,15,7]", "7:[2,8]", "8:[7,38]", "15:[2]", "38:[8]"]))

print("should be: ", "1:82,2:53,3:80,4:79,5:70,7:46,8:38,15:68,38:45")
