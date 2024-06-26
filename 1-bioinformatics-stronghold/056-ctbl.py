from utils import parse_newick_to_rooted_tree


def _get_species_idxs(tree):
    from uuid import UUID

    species = []
    def _gather_species(tree):
        try:
            UUID(tree.key)
            assert tree.children is not None
            for child in tree.children:
                _gather_species(child)
        except ValueError:
            if tree.children:   # NOTE: this allows species that are internal nodes
                for child in tree.children:
                    _gather_species(child)
            species.append(tree.key)
    _gather_species(tree)

    return {spec: idx for (idx, spec) in enumerate(sorted(species))}


def gen_char_table(tree):
    from collections import defaultdict

    species_traits, species_idxs = defaultdict(list), _get_species_idxs(tree)
    def _set_traits_get_descendants(tree):
        node_label = tree.key
        if tree.children is None:   # leaf nodes must necessarily be species
            assert node_label in species_idxs
            return [node_label]
        else:
            descendant_species = []
            for child in tree.children:
                descendant_species += _set_traits_get_descendants(child)
            species_w_trait = (descendant_species + [node_label]
                               if (node_label in species_idxs) else
                               descendant_species)
            for spec in species_w_trait:
                species_traits[spec].append(tree.key)
            return species_w_trait
    _ = _set_traits_get_descendants(tree)

    trait_species = defaultdict(list)
    for (spec, traits) in species_traits.items():
        for t in traits:
            trait_species[t].append(spec)

    char_table, n_species = [], len(species_idxs)
    for _, species in trait_species.items():
        if 1 < len(species) < n_species:
            trait_arr = [0] * n_species
            for spec in species:
                trait_arr[species_idxs[spec]] = 1
            char_table.append(trait_arr)

    return char_table


if __name__ == "__main__":
    nwck = "(dog,((elephant,mouse),robot),cat);"
    tree = parse_newick_to_rooted_tree(nwck)

    char_table = gen_char_table(tree)
    assert char_table == [[0,0,1,1,0],[0,0,1,1,1]]

    for row in char_table:
        print("".join(str(x) for x in row))
