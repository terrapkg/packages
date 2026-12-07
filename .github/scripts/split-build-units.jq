{
  build_matrix: [.[] | select(.name | startswith("group-") | not) | .packages[]],
  group_units: [.[] | select(.name | startswith("group-")) | {group: .packages[0].labels.group, packages}]
}
| to_entries[]
| "\(.key)=\(.value | tojson)"
