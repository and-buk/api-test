# System Patterns

## System Architecture
- Модульная архитектура тестов
- Разделение по функциональным областям
- Использование fixtures для общих ресурсов
- Конфигурация через pytest.ini

## Key Technical Decisions
- Использование pytest как основной фреймворк
- Структурированные fixtures для организации тестовых данных
- Модульная организация тестов в директории tests/
- Использование констант и моделей для типизации

## Design Patterns in Use
- Factory pattern для создания тестовых данных
- Fixture pattern для настройки тестовой среды
- Page Object pattern для организации API вызовов
- Data-driven testing для параметризации тестов

## Component Relationships
- fixtures/ - общие ресурсы и конфигурация
- tests/ - непосредственно тесты
- common/ - общие утилиты и декораторы
- models/ - структуры данных для API

## Critical Implementation Paths
- Инициализация тестовой среды через fixtures
- Автоматическая загрузка тестов через pytest
- Валидация ответов API через модели
- Обработка ошибок и исключений