import heapq

STATION_TIME = 2    # دقايق بين كل محطتين (تقديري)
TRANSFER_TIME = 5   # دقايق التبديل (تقديري)

def s(text):
    return [x.strip() for x in text.split(",")]

L3 = s("Adly Mansour, El Haykestep, Omar Ibn El Khattab, Qubaa, Hesham Barakat, El Nozha, Nadi El Shams, Alf Maskan, Heliopolis, Haroun, Al Ahram, Koleyet El Banat, Stadium, Fair Zone, Abbassia, Abdou Pasha, El Geish, Bab El Shaaria, Attaba, Nasser, Maspero, Safaa Hegazy, Kit Kat")

LINES = {
    "1": s("Helwan, Ain Helwan, Helwan University, Wadi Hof, Hadayek Helwan, El Maasara, Tora El Asmant, Kozzika, Tora El Balad, Thakanat El Maadi, Maadi, Hadayek El Maadi, Dar El Salam, El Zahraa, Mar Girgis, El Malek El Saleh, Sayeda Zeinab, Saad Zaghloul, Sadat, Nasser, Orabi, Al Shohadaa, Ghamra, El Demerdash, Manshiet El Sadr, Kobri El Qobba, Hammamat El Qobba, Saray El Qobba, Hadayek El Zaitoun, Helmeyet El Zaitoun, El Matareyya, Ain Shams, Ezbet El Nakhl, El Marg, New El Marg"),
    "2": s("Shubra El Kheima, Koliet El Zeraa, Mezallat, Khalafawy, St Teresa, Rod El Farag, Massara, Al Shohadaa, Attaba, Mohamed Naguib, Sadat, Opera, Dokki, El Bohooth, Cairo University, Faisal, Giza, Omm El Misryeen, Sakiat Mekki, El Mounib"),
    # الخط التالت بيتفرع بعد الكيت كات
    "3A": L3 + s("Sudan, Imbaba, El Bohy, El Qawmia, Ring Road, Rod El Farag Axis"),
    "3B": L3 + s("Tawfikia, Wadi El Nil, Gamat El Dowal, Boulak El Dakrour, Cairo University"),
}

def build_graph():
    graph = {}  # (station, line) -> neighbours
    for line, stations in LINES.items():
        for a, b in zip(stations, stations[1:]):
            graph.setdefault((a, line), []).append((b, line))
            graph.setdefault((b, line), []).append((a, line))
    for station, line in list(graph):
        graph[(station, line)] += [(st, l) for st, l in graph if st == station and l != line]
    return graph

GRAPH = build_graph()

def find_route(start, end, mode="time"):
    """mode: 'time' أسرع وقت، 'stations' أقل محطات"""
    if not any(st == start for st, _ in GRAPH) or not any(st == end for st, _ in GRAPH):
        raise ValueError("محطة غير موجودة")

    queue = [((0, 0), 0, 0, [node]) for node in GRAPH if node[0] == start]
    heapq.heapify(queue)
    visited = set()

    while queue:
        _, minutes, stops, path = heapq.heappop(queue)
        node = path[-1]
        if node[0] == end:
            return {"minutes": minutes, "stations": stops, "path": path}
        if node in visited:
            continue
        visited.add(node)
        for nxt in GRAPH[node]:
            transfer = nxt[0] == node[0]
            m = minutes + (TRANSFER_TIME if transfer else STATION_TIME)
            n = stops + (0 if transfer else 1)
            key = (m, n) if mode == "time" else (n, m)
            heapq.heappush(queue, (key, m, n, path + [nxt]))

def print_route(result):
    path = result["path"]
    for i, (station, line) in enumerate(path):
        if i and station == path[i - 1][0]:
            print(f"  ** بدّل للخط {line} **")
        else:
            print(f"{station}  (خط {line})")
    print(f"\nعدد المحطات: {result['stations']} | الوقت التقريبي: {result['minutes']} دقيقة")

if __name__ == "__main__":
    start = input("From: ").strip()
    end = input("To: ").strip()
    mode = input("Mode (time/stations): ").strip() or "time"
    try:
        print_route(find_route(start, end, mode))
    except ValueError as e:
        print(e)
