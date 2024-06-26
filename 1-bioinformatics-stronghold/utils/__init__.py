def parse_fasta(fasta, load_as_dict=False, single_str=False):
    labeled_segs, seg_id, curr_seg = {}, None, ""

    for line in fasta.strip().split("\n") + [">"]:
        if line.startswith(">"):
            if seg_id:
                labeled_segs[seg_id] = curr_seg
            seg_id, curr_seg = line[1:], ""
        else:
            curr_seg += line

    # NOTE: (load_as_dict and single_str) case is not properly handled
    return (labeled_segs if load_as_dict else
            list(labeled_segs.values())[0] if single_str else
            labeled_segs.values())


def transcribe_dna(dna):
    return "".join("U" if c == "T" else c for c in dna)


codon_table = {
    "UUU": "F", "CUU": "L", "AUU": "I", "GUU": "V", "UUC": "F", "CUC": "L", "AUC": "I", "GUC": "V", "UUA": "L", "CUA": "L", "AUA": "I", "GUA": "V", "UUG": "L", "CUG": "L", "AUG": "M", "GUG": "V",
    "UCU": "S", "CCU": "P", "ACU": "T", "GCU": "A", "UCC": "S", "CCC": "P", "ACC": "T", "GCC": "A", "UCA": "S", "CCA": "P", "ACA": "T", "GCA": "A", "UCG": "S", "CCG": "P", "ACG": "T", "GCG": "A",
    "UAU": "Y", "CAU": "H", "AAU": "N", "GAU": "D", "UAC": "Y", "CAC": "H", "AAC": "N", "GAC": "D", "UAA": "Stop", "CAA": "Q", "AAA": "K", "GAA": "E", "UAG": "Stop", "CAG": "Q", "AAG": "K", "GAG": "E",
    "UGU": "C", "CGU": "R", "AGU": "S", "GGU": "G", "UGC": "C", "CGC": "R", "AGC": "S", "GGC": "G", "UGA": "Stop", "CGA": "R", "AGA": "R", "GGA": "G", "UGG": "W", "CGG": "R", "AGG": "R", "GGG": "G",
}

def translate_rna(rna):
    protein = ""
    for i in range(0, len(rna), 3):
        aa = codon_table[rna[i: i+3]]
        if aa == "Stop":
            break
        protein += aa

    return protein


def translate_dna(dna):
    return translate_rna(transcribe_dna(dna))


def get_reverse_complement(dna):
    complements = {
        "A": "T",
        "C": "G",
        "G": "C",
        "T": "A",
    }
    return "".join(complements[c] for c in dna[::-1])


def parse_newick_to_edge_map(newick, has_weights=False):
    from collections import defaultdict

    assert newick[-1] == ";"

    edge_map = defaultdict(list)
    def _map_edges(tree, parent, has_weights, weights_are_int):
        if has_weights:
            (name, dist_p), children = tree.popitem()
            if weights_are_int:
                dist_p = int(dist_p)
        else:
            name, children = tree.popitem()
            dist_p = None

        if parent:
            edge_map[parent].append((name, dist_p) if has_weights else name)
            edge_map[name].append((parent, dist_p) if has_weights else parent)

        if children:
            for subtree in children:
                _map_edges(subtree, name, has_weights, weights_are_int)

    has_weights = ":" in newick
    weights_are_int = "." not in newick

    tree = _parse_tree_expr(newick[:-1], has_weights)
    _map_edges(tree, None, has_weights, weights_are_int)

    return edge_map


def parse_newick_to_rooted_tree(newick):
    from uuid import UUID

    class TreeNode:
        def __init__(self, key, children=None):
            self.key = key
            self.children = children

        def __repr__(self):
            try:
                UUID(self.key)
                label = f"{self.key[:8]}.."
            except ValueError:
                label = self.key
            return (f"{label}" if not self.children else
                    f"{{{label}: {[ch for ch in self.children]}}}")

    def build_rooted_tree(tree):
        label, children = tree.popitem()
        return TreeNode(label,
                        (None if not children else
                         [build_rooted_tree(ch) for ch in children]))

    assert newick[-1] == ";"
    return build_rooted_tree(_parse_tree_expr(newick[:-1], False))


# TODO: also parse by using an iterative stack
def _parse_tree_expr(tree_expr, has_weights):
    # if the tree-expr does not encode an internal node, then it must be a leaf node
    if not tree_expr.startswith("("):
        name, weight = _get_node_name_and_maybe_weight(tree_expr, has_weights)
        return {name: None} if weight is None else {(name, weight): None}

    from string import ascii_letters, digits

    assert tree_expr[0] == "("  # ensure subtree is an internal (since it's not a leaf)
    label_str, st_expr, depth = "", "", 0
    for c in tree_expr:
        depth += 1 if c == "(" else -1 if c == ")" else 0

        if depth == 1 and c in "( " or depth == 0 and c == ")":
            continue            # skip the surrounding parens & spaces at the top-level
        elif depth == 0 and c in f"{ascii_letters}{digits}_.:":
            label_str += c      # this must be the internal node's label (name & weight)
        elif depth == 1 and c == ",":
            st_expr += "|"      # these are the delimiters for the top-level subtrees
        else:
            st_expr += c

    name, weight = _get_node_name_and_maybe_weight(label_str, has_weights)
    label = name if weight is None else (name, weight)
    return {label: [_parse_tree_expr(sexp, has_weights) for sexp in st_expr.split("|")]}


def _get_node_name_and_maybe_weight(label_str, has_weight):
    if has_weight:
        if ":" in label_str:
            name_label, wstr = label_str.split(":", maxsplit=1)
            assert wstr.replace(".", "", 1).isdigit()
            return _get_node_name(name_label), float(wstr)
        else:
            return _get_node_name(label_str), 0.0
    else:
        return _get_node_name(label_str), None


def _get_node_name(name_label):
    from uuid import uuid4
    from string import ascii_letters

    if name_label == "":
        return str(uuid4())
    elif all(c in f"{ascii_letters}_" for c in name_label):
        return name_label
    else:
        raise Exception("this should never be reached")
