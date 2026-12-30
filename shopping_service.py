# shopping_service.py - ST-1 (STU-203): עגלת קניות
from typing import Callable

from services import CourseService
from strategies import IPricingStrategy


class ShoppingService:

    def __init__(self, course_service: CourseService):
        """ה-CourseService מוזרק מבחוץ (Dependency Injection), לא נוצר כאן."""
        self._course_service = course_service
        self._items = []

    def add_to_cart(self, course_id) -> bool:
        """
        מוסיפה קורס לעגלה.
        מחזירה True אם נוסף, False אם כבר נמצא בעגלה.
        זורקת ValueError אם הקורס לא קיים (העגלה לא משתנה).
        """
        course = self._course_service.get_course_by_id(course_id)
        if course is None:
            raise ValueError(f"Course '{course_id}' not found")
        if any(item["id"] == course_id for item in self._items):
            return False
        self._items.append(course)
        return True

    def get_items(self) -> list:
        """מחזירה עותק של הרשימה, כדי שלא ישנו את העגלה מבחוץ."""
        return list(self._items)

    def calculate_total(self, strategy_for: Callable[[dict], IPricingStrategy]):
        """
        מסכמת את מחירי הקורסים, כל קורס לפי האסטרטגיה שלו.
        strategy_for היא פונקציה: course -> IPricingStrategy.
        בחירת ההנחה נשארת אצל הלקוח (Client), לא כאן.
        """
        return sum(
            self._course_service.calculate_price(strategy_for(course), course["price"])
            for course in self._items
        )
