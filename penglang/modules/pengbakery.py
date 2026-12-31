from dataclasses import dataclass
from .pengfood import PenguinFoodRecipe, PenguinDish
from .pengpenguin import Penguin
from .pengerror import make_error
PenguinDishNotFoundError = make_error("PenguinDishNotFoundError")
PenguinCustomerNotFoundError = make_error("PenguinCustomerNotFoundError")

@dataclass
class PenguinBakery[T=Penguin]:
    available_pastries: list[PenguinFoodRecipe] | None = None
    current_pastries: list[PenguinDish] | None = None
    customers: list[T] | None = None

    def __post_init__(self):
        if self.customers is None:
            self.customers = []
        if self.available_pastries is None:
            self.available_pastries = []
        if self.current_pastries is None:
            self.current_pastries = []
            
    def add_existing_pastry(self, pastry: PenguinDish):
        for available_pastry in self.available_pastries:
            if available_pastry.name == pastry.food.name:
                break
        else:
            raise PenguinDishNotFoundError(f"pastry {pastry} not found. make sure it is an available pastry (if not, try 'add_available_pastry'.)")
        
        self.current_pastries.append(pastry)
        
    def add_available_pastry(self, pastry_recipe: PenguinFoodRecipe):
        self.available_pastries.append(pastry_recipe)
            
    def serve_customer(self, customer: T, pastry: PenguinDish):
        if pastry not in self.current_pastries:
            raise PenguinDishNotFoundError(f"dish {pastry!r} not found. make sure it is an actual pastry.")
        
        if customer not in self.customers:
            raise PenguinCustomerNotFoundError(f"customer {customer} not found.")
        
        self.current_pastries.remove(pastry)
        self.customers.remove(customer)

    def invite_customer(self, customer: T):
        self.customers.append(customer)
    def __contains__(self, item):
        return item in self.current_pastries

    def __getitem__(self, item):
        return self.current_pastries[item]