class Node:
    """Node trong danh sách liên kết đơn lưu mã một bài hát."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class Playlist:
    """Danh sách phát dùng danh sách liên kết đơn với head, tail, size."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def add_first(self, value):
        node = Node(value)
        node.next = self.head
        self.head = node
        if self.tail is None:
            self.tail = node
        self.size += 1

    def add_last(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def find(self, value):
        current = self.head
        while current is not None:
            if current.value == value:
                return True
            current = current.next
        return False

    def to_text(self):
        result = ""
        current = self.head
        while current is not None:
            result += f"{current.value} -> "
            current = current.next
        return result + "None"


def play_now(playlist, code):
    # Chuyển bài có mã code lên đầu danh sách phát. Trả True nếu bài có trong danh sách, False nếu không.
    if playlist.head is None:
        return False
    if playlist.head.value == code:
        return True

    prev = playlist.head
    while prev.next is not None:
        if prev.next.value == code:
            if prev.next is playlist.tail:
                playlist.tail = prev
            prev.next = prev.next.next
            playlist.size -= 1
            playlist.add_first(code)
            return True
        prev = prev.next

    return False


if __name__ == "__main__":
    playlist = Playlist()
    for code in ["ZM001", "ZM002", "ZM003", "ZM004"]:
        playlist.add_last(code)
    print("Phát ngay ZM003:", play_now(playlist, "ZM003"))
    print("Danh sách phát:", playlist.to_text(), "| số bài:", playlist.size)
    print("Phát ngay ZM004:", play_now(playlist, "ZM004"))
    print("Danh sách phát:", playlist.to_text(), "| bài cuối:", playlist.tail.value)
    print("Phát ngay ZM004 lần nữa:", play_now(playlist, "ZM004"))
    print("Phát ngay ZM999:", play_now(playlist, "ZM999"))
    playlist.add_last("ZM005")
    print("Danh sách phát:", playlist.to_text(), "| số bài:", playlist.size)

    # Danh sách mới tạo, chưa có bài nào
    empty = Playlist()
    print("Phát ngay trên danh sách mới:", play_now(empty, "ZM001"))
