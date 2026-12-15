
from collections import deque


def solve_fsm(
    transitions: dict[int, list[tuple[str, int]]],
    start_state: int,
    accept_state: int,
) -> str | None:
    """
    Finds the shortest input string leading from start_state to accept_state.
    `transitions` maps: state_id -> [(char, next_state_id), ...]
    """
    queue = deque([(start_state, "")])
    visited = {start_state}

    while queue:
        current_state, path = queue.popleft()

        if current_state == accept_state:
            return path

        for char, next_state in transitions.get(current_state, []):
            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, path + char))

    return None


def main() -> None:
    # Sample state-transition graph demonstrating the BFS solver structure
    # (In the full binary, transitions are parsed directly from the PE's jump/state table)
    sample_transitions: dict[int, list[tuple[str, int]]] = {
        0: [("f", 1), ("a", 99)],
        1: [("l", 2), ("x", 99)],
        2: [("a", 3)],
        3: [("r", 4)],
        4: [("e", 5)],
    }

    recovered_path = solve_fsm(sample_transitions, start_state=0, accept_state=5)
    if recovered_path:
        print(f"[+] Valid FSM traversal path found: {recovered_path!r}")
    else:
        print("[-] No valid path found to accept state.")


if __name__ == "__main__":
    main()
