from django.db import models
from django.conf import settings

class Tag(models.Model):
    tag = models.CharField('Тег', max_length=20)
    
    def __str__(self):
        return self.tag

class Birthday(models.Model):
    first_name = models.CharField('Имя', max_length=20)
    last_name = models.CharField('Фамилия', blank=False, help_text='Необязательное поле', max_length=255)
    birthday = models.DateField('Дата рождения')
    tags = models.ManyToManyField(
        Tag,
        verbose_name='Теги',
        blank=True,
        help_text='Удерживайте Ctrl для выбора нескольких вариантов'
    )

    def __str__(self):
        return f'{self.first_name} {self.last_name}'

class Congratulation(models.Model):
    text = models.TextField('Текст поздравления')
    birthday = models.ForeignKey(
        Birthday, 
        on_delete=models.CASCADE,
        related_name='congratulations',
    )
    created_at = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    class Meta:
        ordering = ('created_at',)