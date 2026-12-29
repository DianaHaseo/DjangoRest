from django.db import models


class Course(models.Model):
    """Модель курса."""

    name = models.CharField(
        max_length=255,
        verbose_name='Название курса'
    )
    preview = models.ImageField(
        upload_to='courses/',
        blank=True,
        null=True,
        verbose_name='Изображение курса'
    )
    description = models.TextField(
        blank=True,
        verbose_name='Описание курса'
    )

    class Meta:
        verbose_name = 'Курс'
        verbose_name_plural = 'Курсы'

    def __str__(self):
        return self.name

class Lesson(models.Model):
    """Модель урока."""

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='lessons',
        verbose_name='Курс'
    )
    name = models.CharField(
        max_length=255,
        verbose_name='Название урока'
    )
    description = models.TextField(
        blank=True,
        verbose_name='Описание урока'
    )
    preview = models.ImageField(
        upload_to='lessons/',
        blank=True,
        null=True,
        verbose_name='Изображение урока'
    )
    video_url = models.URLField(
        blank=True,
        verbose_name='Ссылка на видео'
    )

    class Meta:
        verbose_name = 'Урок'
        verbose_name_plural = 'Уроки'

    def __str__(self):
        return self.name
