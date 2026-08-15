def follow_tree(all_nodes, previous_node, current_node, node_list):
    # print("following tree from: ", current_node, "incoming list: ", node_list)

    def filter_originating_node(node):
        return node != previous_node

    def filter_already_checked_node(node):
        return node not in node_list

    all_linked_nodes = all_nodes[current_node]

    # print("following tree from: ", current_node, "node is linked to: ", all_linked_nodes)

    with_already_checked_removed = list(filter(filter_already_checked_node, all_linked_nodes))
    with_originating_removed = list(filter(filter_originating_node, with_already_checked_removed))

    # print(with_originating_removed)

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
    city_nodes_details = {}

    for city_node_string in strArr:
        city_node = city_node_string.split(':')

        child_node_list = []

        for node in city_node[1].strip('[]').split(','):
            child_node_list.append(int(node))

        city_nodes_details[int(city_node[0])] = child_node_list

    print(city_nodes_details)

    city_node_traffic = {}

    # for each node attached, find each node in that direction and add that all together
    for city_node, root_nodes in city_nodes_details.items():
        traffic = []  # For each direction, get the total, then we can take the max later

        print(city_node)

        # for each rootnode, follow the tree
        for node in root_nodes:
            list_of_nodes = [node]
            list_of_nodes.extend(follow_tree(all_nodes=city_nodes_details, previous_node=city_node, current_node=node, node_list=[]))

            print(node , list_of_nodes)

            traffic.append(sum(list_of_nodes))

        print("Traffic", traffic)

        city_node_traffic[city_node] = max(traffic)  # total of connected nodes

    traffic_strings = []

    for start_node, traffic_volume in sorted(city_node_traffic.items()):
        traffic_strings.append(f"{start_node}:{traffic_volume}")

    return ",".join(traffic_strings)


# keep this function call here
print(CityTraffic(["1:[5]", "4:[5]", "3:[5]", "5:[1,4,3,2]", "2:[5,15,7]", "7:[2,8]", "8:[7,38]", "15:[2]", "38:[8]"]))

###
# 1:    5 > 4,3,2 > 15 > 7 > 8 > 38 = 82
# 2:    5,15,7 > 1,4,3,8 > 38 =
###


print("should be: ", "1:82,2:53,3:80,4:79,5:70,7:46,8:38,15:68,38:45")
