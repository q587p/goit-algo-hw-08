
# -*- coding: utf-8 -*-

from __future__ import annotations
from typing import Iterable, List, Tuple
import heapq

def min_merge_cost(cables: Iterable[int], return_plan: bool = False):
    """
    Повертає мінімальну можливу суму витрат на об'єднання.
    Якщо return_plan=True, додатково повертає список кроків (a, b, a+b).
    Порожній список або один кабель -> 0 (нічого з'єднувати).
    """
    heap: List[int] = list(cables)
    if not heap or len(heap) == 1:
        return (0, []) if return_plan else 0

    heapq.heapify(heap)
    total = 0
    plan: List[Tuple[int, int, int]] = []

    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        cost = a + b
        total += cost
        heapq.heappush(heap, cost)
        if return_plan:
            plan.append((a, b, cost))

    return (total, plan) if return_plan else total

if __name__ == "__main__":
    # Демонстрація
    cables = [8, 4, 6, 12]
    total, plan = min_merge_cost(cables, return_plan=True)
    print("Мінімальна сума витрат:", total)   # очікується 58
    print("Кроки (a, b, a+b):", plan)
