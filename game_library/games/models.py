from django.db import models

class Game(models.Model):
    # Вариант 6: Библиотека видеоигр
    title = models.CharField(max_length=200, verbose_name="Название")
    developer = models.CharField(max_length=100, verbose_name="Разработчик")
    GENRE_CHOICES = [
        ('RPG', 'Ролевая'),
        ('Action', 'Экшен'),
        ('Adventure', 'Приключения'),
        ('Strategy', 'Стратегия'),
        ('Simulator', 'Симулятор'),
        ('Shooter', 'Шутер'),
        ('Puzzle', 'Головоломка'),
        ('Horror', 'Хоррор'),
    ]
    genre = models.CharField(max_length=20, choices=GENRE_CHOICES, verbose_name="Жанр")
    PLATFORM_CHOICES = [
        ('PC', 'PC'),
        ('PlayStation', 'PlayStation'),
        ('Xbox', 'Xbox'),
        ('Nintendo', 'Nintendo Switch'),
        ('Mobile', 'Mobile'),
    ]
    platform = models.CharField(max_length=20, choices=PLATFORM_CHOICES, verbose_name="Платформа")
    release_date = models.DateField(verbose_name="Дата выхода")
    # Добавим опциональное поле "Описание" для лучшего примера поиска
    description = models.TextField(blank=True, verbose_name="Описание")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Игра'
        verbose_name_plural = 'Игры'