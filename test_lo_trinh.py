from lo_trinh import Route


def test_insert_into_empty_route():
    route = Route()
    route.insert(0, "Nhà")
    assert route.stops() == ["Nhà"]
    assert len(route) == 1


def test_insert_when_storage_is_full():
    route = Route()
    route.append("A")
    route.append("B")
    assert route._size == route._capacity == 2

    route.insert(1, "X")

    assert route.stops() == ["A", "X", "B"]
    assert route._capacity == 4
    assert route.moves == 1


def test_insert_at_negative_index():
    route = Route()
    for stop in ("A", "B", "C"):
        route.append(stop)

    route.insert(-1, "X")

    assert route.stops() == ["A", "B", "X", "C"]


def test_insert_beyond_end_appends():
    route = Route()
    route.append("A")
    route.append("B")

    route.insert(99, "X")

    assert route.stops() == ["A", "B", "X"]
