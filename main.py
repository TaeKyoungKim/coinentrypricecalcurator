import tkinter as tk
from tkinter import ttk, messagebox
from typing import Optional


class CryptoPositionCalculator:
    """암호화폐 포지션 사이즈 계산기"""

    @staticmethod
    def calculate_position_size(
        entry_price: float,
        stop_loss_price: float,
        max_loss_amount: float,
        leverage: float = 1.0
    ) -> dict:
        """
        포지션 사이즈 계산

        Args:
            entry_price: 진입 가격
            stop_loss_price: 손절 가격
            max_loss_amount: 최대 손실 금액
            leverage: 레버리지 배율 (기본값: 1)

        Returns:
            계산 결과 딕셔너리
        """
        # 가격 차이 계산
        price_difference = abs(entry_price - stop_loss_price)

        if price_difference == 0:
            raise ValueError("진입가격과 손절가격이 같을 수 없습니다.")

        # 포지션 타입 결정
        if stop_loss_price < entry_price:
            position_type = "롱 (Long)"
        else:
            position_type = "숏 (Short)"

        # 수량 계산
        quantity = max_loss_amount / price_difference

        # 손실 퍼센트 계산
        loss_percentage = (price_difference / entry_price) * 100

        # 총 포지션 가치 (레버리지 적용 전)
        total_position_value = entry_price * quantity

        # 필요 증거금 (레버리지 적용)
        required_margin = total_position_value / leverage

        # 위험 비율 (증거금 대비 손실)
        risk_ratio = (max_loss_amount / required_margin) * 100 if required_margin > 0 else 0

        # 청산가격 계산 (단순화된 계산)
        if position_type == "롱 (Long)":
            # 롱: 가격이 하락하여 증거금이 소진되는 지점
            liquidation_price = entry_price * (1 - 1/leverage)
        else:
            # 숏: 가격이 상승하여 증거금이 소진되는 지점
            liquidation_price = entry_price * (1 + 1/leverage)

        return {
            "quantity": quantity,
            "position_type": position_type,
            "price_difference": price_difference,
            "loss_percentage": loss_percentage,
            "total_position_value": total_position_value,
            "required_margin": required_margin,
            "risk_ratio": risk_ratio,
            "leverage": leverage,
            "liquidation_price": liquidation_price
        }


class CalculatorUI:
    """계산기 UI 클래스"""

    def __init__(self, root):
        self.root = root
        self.root.title("암호화폐 포지션 계산기")
        self.root.geometry("600x650")
        self.root.resizable(False, False)

        # 스타일 설정
        self.setup_styles()

        # UI 구성
        self.create_widgets()

    def setup_styles(self):
        """스타일 설정"""
        style = ttk.Style()
        style.theme_use('clam')

        # 버튼 스타일
        style.configure('Calculate.TButton',
                       font=('맑은 고딕', 11, 'bold'),
                       padding=10)

        # 레이블 스타일
        style.configure('Title.TLabel',
                       font=('맑은 고딕', 16, 'bold'),
                       foreground='#2c3e50')

        style.configure('Input.TLabel',
                       font=('맑은 고딕', 10),
                       foreground='#34495e')

        style.configure('Result.TLabel',
                       font=('맑은 고딕', 10, 'bold'),
                       foreground='#27ae60')

    def create_widgets(self):
        """위젯 생성"""
        # 메인 프레임
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # 타이틀
        title_label = ttk.Label(
            main_frame,
            text="🪙 암호화폐 포지션 계산기",
            style='Title.TLabel'
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))

        # 입력 섹션
        input_frame = ttk.LabelFrame(main_frame, text="입력 정보", padding="15")
        input_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 20))

        # 진입가격
        ttk.Label(input_frame, text="진입 가격:", style='Input.TLabel').grid(
            row=0, column=0, sticky=tk.W, pady=5
        )
        self.entry_price_var = tk.StringVar()
        self.entry_price_entry = ttk.Entry(
            input_frame,
            textvariable=self.entry_price_var,
            font=('맑은 고딕', 10),
            width=25
        )
        self.entry_price_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))

        # 손절가격
        ttk.Label(input_frame, text="손절 가격:", style='Input.TLabel').grid(
            row=1, column=0, sticky=tk.W, pady=5
        )
        self.stop_loss_var = tk.StringVar()
        self.stop_loss_entry = ttk.Entry(
            input_frame,
            textvariable=self.stop_loss_var,
            font=('맑은 고딕', 10),
            width=25
        )
        self.stop_loss_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))

        # 최대 손실 금액
        ttk.Label(input_frame, text="최대 손실 금액:", style='Input.TLabel').grid(
            row=2, column=0, sticky=tk.W, pady=5
        )
        self.max_loss_var = tk.StringVar()
        self.max_loss_entry = ttk.Entry(
            input_frame,
            textvariable=self.max_loss_var,
            font=('맑은 고딕', 10),
            width=25
        )
        self.max_loss_entry.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))

        # 레버리지
        ttk.Label(input_frame, text="레버리지 (배율):", style='Input.TLabel').grid(
            row=3, column=0, sticky=tk.W, pady=5
        )
        self.leverage_var = tk.StringVar(value="1")
        self.leverage_entry = ttk.Entry(
            input_frame,
            textvariable=self.leverage_var,
            font=('맑은 고딕', 10),
            width=25
        )
        self.leverage_entry.grid(row=3, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))

        # 계산 버튼
        calculate_btn = ttk.Button(
            main_frame,
            text="계산하기",
            style='Calculate.TButton',
            command=self.calculate
        )
        calculate_btn.grid(row=2, column=0, columnspan=2, pady=(0, 20))

        # 결과 섹션
        result_frame = ttk.LabelFrame(main_frame, text="계산 결과", padding="15")
        result_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E))

        # 결과 텍스트
        self.result_text = tk.Text(
            result_frame,
            height=16,
            width=50,
            font=('맑은 고딕', 10),
            bg='#ecf0f1',
            fg='#2c3e50',
            relief=tk.FLAT,
            padx=10,
            pady=10
        )
        self.result_text.grid(row=0, column=0, sticky=(tk.W, tk.E))
        self.result_text.config(state=tk.DISABLED)

        # 스크롤바
        scrollbar = ttk.Scrollbar(result_frame, orient=tk.VERTICAL, command=self.result_text.yview)
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.result_text.config(yscrollcommand=scrollbar.set)

        # 컬럼 설정
        input_frame.columnconfigure(1, weight=1)
        result_frame.columnconfigure(0, weight=1)

    def validate_input(self) -> tuple[Optional[float], Optional[float], Optional[float], Optional[float]]:
        """입력값 검증"""
        try:
            entry_price = float(self.entry_price_var.get())
            stop_loss = float(self.stop_loss_var.get())
            max_loss = float(self.max_loss_var.get())
            leverage = float(self.leverage_var.get())

            if entry_price <= 0:
                raise ValueError("진입 가격은 0보다 커야 합니다.")
            if stop_loss <= 0:
                raise ValueError("손절 가격은 0보다 커야 합니다.")
            if max_loss <= 0:
                raise ValueError("최대 손실 금액은 0보다 커야 합니다.")
            if leverage <= 0:
                raise ValueError("레버리지는 0보다 커야 합니다.")
            if leverage > 125:
                raise ValueError("레버리지는 125배 이하로 설정해주세요.")
            if entry_price == stop_loss:
                raise ValueError("진입 가격과 손절 가격이 같을 수 없습니다.")

            return entry_price, stop_loss, max_loss, leverage

        except ValueError as e:
            if "could not convert" in str(e):
                messagebox.showerror("입력 오류", "모든 필드에 숫자를 입력해주세요.")
            else:
                messagebox.showerror("입력 오류", str(e))
            return None, None, None, None

    def calculate(self):
        """계산 실행"""
        # 입력값 검증
        entry_price, stop_loss, max_loss, leverage = self.validate_input()

        if entry_price is None:
            return

        try:
            # 계산 수행
            calculator = CryptoPositionCalculator()
            result = calculator.calculate_position_size(entry_price, stop_loss, max_loss, leverage)

            # 결과 표시
            self.display_result(entry_price, stop_loss, max_loss, leverage, result)

        except Exception as e:
            messagebox.showerror("계산 오류", f"계산 중 오류가 발생했습니다:\n{str(e)}")

    def display_result(self, entry_price: float, stop_loss: float, max_loss: float, leverage: float, result: dict):
        """결과 표시"""
        self.result_text.config(state=tk.NORMAL)
        self.result_text.delete(1.0, tk.END)

        result_text = f"""
{'='*50}
포지션 정보
{'='*50}

포지션 타입: {result['position_type']}
레버리지: {leverage}x

진입 가격: {entry_price:,.2f} USDT
손절 가격: {stop_loss:,.2f} USDT
청산 가격: {result['liquidation_price']:,.2f} USDT
가격 차이: {result['price_difference']:,.2f} USDT

{'='*50}
계산 결과
{'='*50}

💰 매수 수량: {result['quantity']:,.6f} 개
📊 총 포지션 가치: {result['total_position_value']:,.2f} USDT
💵 필요 증거금: {result['required_margin']:,.2f} USDT
❌ 최대 손실: {max_loss:,.2f} USDT
📈 손실 퍼센트: {result['loss_percentage']:.2f}%
⚠️  위험 비율: {result['risk_ratio']:.2f}%

{'='*50}
주의: 청산가격은 단순화된 계산입니다.
실제 거래소의 청산가격과 다를 수 있습니다.
{'='*50}
"""

        self.result_text.insert(1.0, result_text)
        self.result_text.config(state=tk.DISABLED)


def main():
    """메인 함수"""
    root = tk.Tk()
    app = CalculatorUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
