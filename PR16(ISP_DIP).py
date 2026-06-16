from abc import ABC, abstractmethod


class Notification(ABC):

    @abstractmethod
    def send(
        self,
        message
    ):
        pass


class EmailNotification(
    Notification
):

    def send(
        self,
        message
    ):
        print(
            f"Email: {message}"
        )


class SMSNotification(
    Notification
):

    def send(
        self,
        message
    ):
        print(
            f"SMS: {message}"
        )


class PushNotification(
    Notification
):

    def send(
        self,
        message
    ):
        print(
            f"Push: {message}"
        )


class NotificationService:

    def __init__(
        self,
        notifier
    ):
        self.notifier = notifier

    def notify(
        self,
        message
    ):
        self.notifier.send(message)


service = NotificationService(
    EmailNotification()
)

service.notify(
    "Нове повідомлення"
)