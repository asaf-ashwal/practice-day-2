from datetime import date

class Book:
    def __init__(self, id, title,author, is_available = True):
        self.id = id
        self.title = title
        self.author = author
        self.is_available = is_available
    
    
    def mark_unavailable(self):
        print('The book was borrowed')
        self.is_available = False
        
    def available_mark(self):
        print('The book was returned')
        self.is_available = True
        
        
# b = Book(12,'momo','moshe')
# b.mark_unavailable()
# b.available_mark()


class Member:
    def __init__(self,id,full_name,active_loans_count = 0):
        self.id = id
        self.full_name = full_name
        self.active_loans_count = active_loans_count
        
    def loans_increment(self):
        self.active_loans_count += 1
        
    def loans_decrement(self):
        if self.active_loans_count < 0:
            self.active_loans_count -= 1    
        else: print('he has 0 books')

    
# n = Member('12','asaf')
# n.loans_decrement()
# print(n.active_loans_count)

        
        
class Loan:
    def __init__(self, loan_id, book_id, member_id, open_date , date_return,status = 'Open' ):
        self.loan_id = loan_id
        self.book_id = book_id
        self.member_id = member_id
        self.open_date = open_date
        self.date_return = date_return
        self.status = status
        
    def loaning(self):
        print(self.status )
        if self.status == 'Open':
            self.status = 'Closed'
            self.date_return = date.today()
        else: print('he has 0 books')
        
        



class Library:
    def __init__(self, books:[],members:[],borrow:Loan):
        self.books = books
        self.members = members
        self.borrow = borrow

    def add_book(self, book):
        self.books.append(book)
    
    def add_member(self, member):
        self.members.append(member)
    def borrow(self, book_id, member_id, date):
        
        