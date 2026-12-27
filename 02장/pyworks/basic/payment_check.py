total = 53000
paid = 13300 * 1          # 한 명만 입금한 상황
if paid >= total:
    print("정산 완료!")
else:
    print(f"아직 {total - paid}원 남았습니다.")
