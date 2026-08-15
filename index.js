function readTree(all_nodes, previous_node, current_node, node_list) {
  const linked_nodes = all_nodes[current_node]
  const linked_nodes_with_removals = linked_nodes.filter((node) => {
    return (parseInt(node) !== parseInt(previous_node) && !node_list.includes(parseInt(node)))
  })

  let output = [...linked_nodes_with_removals]

  linked_nodes_with_removals.forEach((ittr_node) => {
    output = output.concat(readTree(all_nodes, current_node, ittr_node, [...linked_nodes_with_removals, ...node_list]))
  })

  return output
}

function CityTraffic(strArr) {
  const cityNodesDetails = Object.fromEntries(
    strArr.map((t) => {
      const t2 = t.split(":")

      return [parseInt(t2[0]), JSON.parse(t2[1])]
    }),
  );

  const traffic = Object.keys(cityNodesDetails).map((cityNode) => {
    const b = cityNodesDetails[cityNode].map((branchNode) => {
      const nodes = readTree(cityNodesDetails, cityNode, branchNode, [])
      nodes.push(branchNode)
      return nodes.reduce((acc, curr) => {
        return acc + curr
      })
    })
    return `${cityNode}:${Math.max(...b)}`
  })
  return traffic.join(",")
}

console.log(
  CityTraffic([
    "1:[5]",
    "4:[5]",
    "3:[5]",
    "5:[1,4,3,2]",
    "2:[5,15,7]",
    "7:[2,8]",
    "8:[7,38]",
    "15:[2]",
    "38:[8]",
  ]),
)
