class ArrayStack:
    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


class Draft:
    def __init__(self):
        self.words = []
        self.undo_stack = ArrayStack()
        self.redo_stack = ArrayStack()

    def text(self):
        """Có sẵn. Nội dung tin nhắn, "(trống)" nếu chưa có từ nào."""
        return " ".join(self.words) if self.words else "(trống)"


def type_word(draft, text):
    word = text.strip() if isinstance(text, str) else ""
    if not word or len(word) > 20 or any(char.isspace() for char in word):
        raise ValueError("Mỗi lần gõ một từ, 1 đến 20 ký tự")
    draft.words.append(word)
    draft.undo_stack.push(("gõ", word))
    while not draft.redo_stack.is_empty():
        draft.redo_stack.pop()
    return word


def delete_word(draft):
    if not draft.words:
        raise ValueError("Tin nhắn đang trống")
    word = draft.words.pop()
    draft.undo_stack.push(("xóa", word))
    while not draft.redo_stack.is_empty():
        draft.redo_stack.pop()
    return word


def undo(draft):
    if draft.undo_stack.is_empty():
        raise ValueError("Không có thao tác để hoàn tác")
    operation = draft.undo_stack.pop()
    action, word = operation
    if action == "gõ":
        draft.words.pop()
    else:
        draft.words.append(word)
    draft.redo_stack.push(operation)
    return operation


def redo(draft):
    if draft.redo_stack.is_empty():
        raise ValueError("Không có thao tác để làm lại")
    operation = draft.redo_stack.pop()
    action, word = operation
    if action == "gõ":
        draft.words.append(word)
    else:
        draft.words.pop()
    draft.undo_stack.push(operation)
    return operation
