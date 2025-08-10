import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    # Геттеры для получения значений name_items и number_items
    @property
    def name_items(self):
        return self.__name_items

    @property
    def number_items(self):
        return self.__number_items

    #метод для добавления товара в чек
    def add_item_to_cheque(self, name):
        if len(name) == 0 or len(name) > 40:
            raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        elif name not in self.__item_price:
            raise NameError('Позиция отсутствует в товарном справочнике')
        else:
            self.__name_items.append(name)
            self.__number_items += 1

    #метод для удаления товара из чека
    def delete_item_from_check(self, name):
        if name not in self.__name_items:
            raise NameError('Позиция отсутствует в чеке')
        else:
            self.__name_items.remove(name)
            self.__number_items -=1

    #метод для подсчета общей стоимости товаров
    def check_amount(self):
        total = []
        for item in self.__name_items:
            total.append(self.__item_price[item])
        price = sum(total)
        if len(total) > 10:
            price*0.9
        return price
    
    #метод для вычисления НДС для товаров со ставкой 20%
    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        total = []
        for item in self.__name_items:
            if self.__tax_rate[item] == 20:
                twenty_percent_tax.append(item)
        for item in twenty_percent_tax:
            total.append(self.__item_price[item])
        nds_amount = sum(total)*0.2
        if len(self.__name_items) > 10:
            nds_amount*0.9
        return nds_amount
        
        
    #метод для вычисления НДС для товаров со ставкой 10%
    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []
        for item in self.__name_items:
            if self.__tax_rate[item] == 10:
                ten_percent_tax.append(item)
        for item in ten_percent_tax:
            total.append(self.__item_price[item])
        nds_amount = sum(total)*0.1
        if len(self.__name_items) > 10:
            nds_amount*0.9
        return nds_amount
        
    #метод для подсчета общей суммы налогов
    def total_tax(self):
        return self.twenty_percent_tax_calculation() + self.ten_percent_tax_calculation()
    
    #метод для возвращения номера покупателя
    @staticmethod
    def get_telephone_number(telephone_number: int):
        if type(telephone_number) is not int:
            raise ValueError('Необходимо ввести цифры')
        if len(str(telephone_number)) > 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')
        return f'+7{telephone_number}'
        
    #метод для возвращения даты и времени покупки
    @staticmethod
    def get_date_and_time():
        date_and_time = []
        now = datetime.datetime.now()
        date = [['часы', (lambda x: x.hour)(now)], ['минуты', (lambda x: x.minute)(now)], ['день', (lambda x: x.day)(now)], ['месяц', (lambda x: x.month)(now)], ['год', (lambda x: x.year)(now)]]
        for element in date:
            date_and_time.append(f'{element[0]}: {element[1]}')
        return date_and_time
    


    


sales = OnlineSalesRegisterCollector()
sales.add_item_to_cheque('чипсы')
sales.add_item_to_cheque('молоко')
sales.add_item_to_cheque('кола')
sales.add_item_to_cheque('чипсы')
sales.add_item_to_cheque('молоко')
sales.add_item_to_cheque('кола')
sales.add_item_to_cheque('чипсы')
sales.add_item_to_cheque('молоко')
sales.add_item_to_cheque('кола')
print(sales.name_items)
print(sales.number_items)
print(sales.check_amount())
print(sales.twenty_percent_tax_calculation())
print(sales.ten_percent_tax_calculation())
print(sales.total_tax())
print(sales.get_telephone_number(9006333502))
print(sales.get_date_and_time())



