"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def _lay_danh_sach(queue):
    """Hỗ trợ đọc thứ tự các phần tử hiện tại trong hàng từ đầu đến cuối."""
    if hasattr(queue, "to_list"):
        return queue.to_list()

    ket_qua = []
    curr = getattr(queue, "head", None)
    while curr is not None:
        ket_qua.append(curr.value)
        curr = curr.next
    return ket_qua


def test_roi_don_giat_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("DG01")
    q.enqueue("DG02")
    q.enqueue("DG03")

    ket_qua = q.roi_hang("DG03")

    assert ket_qua is True
    assert _lay_danh_sach(q) == ["DG01", "DG02"]
    # Nếu lớp có quản lý tail, kiểm tra tail đã trỏ về phần tử mới ở cuối
    if hasattr(q, "tail") and q.tail is not None:
        assert q.tail.value == "DG02"


def test_roi_don_giat_dau_hang():
    q = LinkedQueue()
    q.enqueue("DG01")
    q.enqueue("DG02")
    q.enqueue("DG03")

    ket_qua = q.roi_hang("DG01")
    assert ket_qua is True
    assert _lay_danh_sach(q) == ["DG02", "DG03"]
    # Kiểm tra head đã chuyển sang node kế tiếp
    if hasattr(q, "head") and q.head is not None:
        assert q.head.value == "DG02"