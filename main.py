import json
from dataclasses import dataclass, field, asdict
from typing import List, Dict
from datetime import datetime

@dataclass
class LearningModule:
    """Class đại diện cho một học phần/chủ đề trong lộ trình AI Integration."""
    id: str
    title: str
    description: str
    weight: float  # Trọng số điểm/hoàn thành (thang điểm 10)
    is_completed: bool = False
    score: float = 0.0

@dataclass
class StudentProfile:
    """Class lưu trữ thông tin sinh viên và tiến độ học tập."""
    student_id: str
    full_name: str
    class_name: str
    modules: List[LearningModule] = field(default_factory=list)

    def calculate_overall_progress(self) -> float:
        """Tính phần trăm hoàn thành lộ trình."""
        if not self.modules:
            return 0.0
        completed_weight = sum(m.weight for m in self.modules if m.is_completed)
        total_weight = sum(m.weight for m in self.modules)
        return round((completed_weight / total_weight) * 100, 2)

    def calculate_gpa(self) -> float:
        """Tính điểm trung bình dựa trên trọng số của các môn đã học."""
        completed_modules = [m for m in self.modules if m.is_completed]
        if not completed_modules:
            return 0.0
        total_weighted_score = sum(m.score * m.weight for m in completed_modules)
        total_weight = sum(m.weight for m in completed_modules)
        return round(total_weighted_score / total_weight, 2)


class AIOrientationManager:
    """
    Hệ thống định hướng học tập tự động cho sinh viên PTIT - K24 (AI Integration).
    """

    def __init__(self, student: StudentProfile):
        self.student = student

    @staticmethod
    def get_default_roadmap() -> List[LearningModule]:
        """Tạo danh sách khung chương trình định hướng chuẩn cho môn học AI Integration."""
        return [
            LearningModule(
                id="MOD01",
                title="Python Advanced & Data Structures",
                description="Nền tảng Python nâng cao, OOP, tối ưu hóa code cho AI.",
                weight=1.5
            ),
            LearningModule(
                id="MOD02",
                title="Machine Learning Core Concepts",
                description="Các thuật toán học máy cơ bản, xử lý dữ liệu với Pandas/Numpy.",
                weight=2.0
            ),
            LearningModule(
                id="MOD03",
                title="Deep Learning & Neural Networks",
                description="Mạng Nơ-ron nhân tạo, PyTorch/TensorFlow cơ bản.",
                weight=2.0
            ),
            LearningModule(
                id="MOD04",
                title="AI Integration & API Services",
                description="Tích hợp OpenAI API, LangChain, Hugging Face vào ứng dụng.",
                weight=2.5
            ),
            LearningModule(
                id="MOD05",
                title="Deployment & MLOps Fundamentals",
                description="Đóng gói ứng dụng AI với Docker, FastAPI, triển khai Cloud.",
                weight=2.0
            )
        ]

    def generate_recommendation(self) -> str:
        """Đưa ra lời khuyên định hướng học tập dựa trên tiến độ hiện tại."""
        progress = self.student.calculate_overall_progress()
        
        if progress == 0:
            return "📌 Lời khuyên: Hãy bắt đầu với MOD01 để củng cố nền tảng Python trước khi tiếp cận các mô hình AI."
        elif progress < 40:
            return "📌 Lời khuyên: Bạn đang ở giai đoạn nền tảng. Hãy tập trung làm bài tập Machine Learning Core để hiểu sâu thuật toán."
        elif progress < 80:
            return "📌 Lời khuyên: Tiến độ rất tốt! Hãy bắt đầu xây dựng các project nhỏ sử dụng LangChain hoặc OpenAI API (MOD04)."
        else:
            return "📌 Lời khuyên: Xuất sắc! Bạn đã nắm vững kiến thức chính. Hãy tập trung vào MLOps và Đóng gói sản phẩm để hoàn thiện đồ án."

    def display_report(self) -> None:
        """In báo cáo định hướng học tập ra màn hình console."""
        print("=" * 60)
        print(f"   BÁO CÁO ĐỊNH HƯỚNG HỌC TẬP - AI INTEGRATION (PTIT K24)")
        print("=" * 60)
        print(f"Mã sinh viên : {self.student.student_id}")
        print(f"Họ và tên    : {self.student.full_name}")
        print(f"Lớp          : {self.student.class_name}")
        print(f"Thời gian tạo: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("-" * 60)
        
        print("DANH SÁCH MÔ ĐUN HỌC TẬP:")
        for idx, mod in enumerate(self.student.modules, start=1):
            status = "✅ Hoàn thành" if mod.is_completed else "⏳ Chưa hoàn thành"
            score_str = f" - Điểm: {mod.score}" if mod.is_completed else ""
            print(f" {idx}. [{mod.id}] {mod.title}")
            print(f"    Trạng thái: {status}{score_str}")
            print(f"    Mô tả: {mod.description}")
            print("-" * 40)

        progress = self.student.calculate_overall_progress()
        gpa = self.student.calculate_gpa()

        print("\nTỔNG QUAN TIẾN ĐỘ:")
        print(f"• Tỷ lệ hoàn thành : {progress}%")
        print(f"• Điểm TB hiện tại : {gpa}/10.0")
        print("-" * 60)
        print(self.generate_recommendation())
        print("=" * 60)

    def export_to_json(self, filename: str = "learning_report.json") -> None:
        """Xuất dữ liệu tiến độ ra file JSON."""
        data = {
            "student_info": {
                "student_id": self.student.student_id,
                "full_name": self.student.full_name,
                "class_name": self.student.class_name
            },
            "summary": {
                "progress_percentage": self.student.calculate_overall_progress(),
                "gpa": self.student.calculate_gpa(),
                "recommendation": self.generate_recommendation()
            },
            "modules": [asdict(m) for m in self.student.modules]
        }
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        print(f"\n[System] Đã xuất báo cáo chi tiết ra file: {filename}")


def main():
    # 1. Khởi tạo thông tin sinh viên PTIT K24
    student = StudentProfile(
        student_id="B24DCCN001",
        full_name="Nguyễn Văn A",
        class_name="D24CQCN01-B"
    )

    # 2. Gán lộ trình học tập mặc định
    manager = AIOrientationManager(student)
    student.modules = manager.get_default_roadmap()

    # 3. Giả lập một số kết quả học tập ban đầu của sinh viên
    student.modules[0].is_completed = True
    student.modules[0].score = 9.0

    student.modules[1].is_completed = True
    student.modules[1].score = 8.5

    # 4. Hiển thị báo cáo định hướng trên Console
    manager.display_report()

    # 5. Xuất báo cáo ra file JSON
    manager.export_to_json("orientation_report.json")


if __name__ == "__main__":
    main()