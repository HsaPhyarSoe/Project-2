from PyQt6.QtCore import QTimer
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import QMainWindow
from gui import *

class Television(QMainWindow, Ui_MainWindow):
    """
    Class containing logic for television
    :cvar min_volume: Minimum volume value
    :cvar max_volume: Maximum_channel value
    :cvar min_channel: Minimum channel value
    :cvar max_channel: Maximum channel value
    """

    min_volume = 0
    max_volume = 10
    min_channel = 0
    max_channel = 9

    def __init__(self, status=False, muted=False, volume=min_volume, channel=min_channel) -> None:
        """
        Method to set default values of television,
        set up timers to toggle widget visibility,
        load default images and icons and connect
        buttons to corresponding logic functions.

        :param status: Whether the television is on or off
        :param muted: Whether the television is muted or unmuted
        :param volume: The level of the television volume
        :param channel: The number of the television channel
        """
        super().__init__()
        self.setupUi(self)
        self.__status = status
        self.__muted = muted
        self.__volume = volume
        self.__channel = channel

        self._setup_timers()
        self._setup_default_state()
        self._setup_button_connections()

    def _setup_timers(self) -> None:
        """
        Helper method to set up timer for widget visibility
        """
        self.visibility_timer_channel = QTimer()
        self.visibility_timer_channel.setSingleShot(True)
        self.visibility_timer_volume = QTimer()
        self.visibility_timer_volume.setSingleShot(True)
        self.visibility_timer_channel.timeout.connect(lambda: self.channel_num_label.setVisible(False))
        self.visibility_timer_volume.timeout.connect(lambda: self.volume_frame.setVisible(False))

    def _setup_default_state(self):
        """
        Helper method to set default screen and icons
        """
        self.off_screen = QPixmap('images/off_image.jpg')
        self.mute_false = QPixmap('images/mute_false.png')
        self.mute_true = QPixmap('images/mute_true.png')
        self.screen_label.setScaledContents(True)
        self.mute_label.setScaledContents(True)
        self.screen_label.setPixmap(self.off_screen)
        self.channel_num_label.setVisible(False)
        self.volume_bar.setFormat('%p')
        self.volume_frame.setVisible(False)
        self.mute_label.setPixmap(self.mute_false)

    def _setup_button_connections(self) -> None:
        """
        Helper method to connect buttons to logic functions
        """
        self.power_button.clicked.connect(lambda: self.power_button_logic())
        self.channel_up_button.clicked.connect(lambda: self.channel_up_logic())
        self.channel_down_button.clicked.connect(lambda: self.channel_down_logic())
        self.one_button.clicked.connect(lambda: self.one_button_logic())
        self.two_button.clicked.connect(lambda: self.two_button_logic())
        self.three_button.clicked.connect(lambda: self.three_button_logic())
        self.four_button.clicked.connect(lambda: self.four_button_logic())
        self.five_button.clicked.connect(lambda: self.five_button_logic())
        self.six_button.clicked.connect(lambda: self.six_button_logic())
        self.seven_button.clicked.connect(lambda: self.seven_button_logic())
        self.eight_button.clicked.connect(lambda: self.eight_button_logic())
        self.nine_button.clicked.connect(lambda: self.nine_button_logic())
        self.zero_button.clicked.connect(lambda: self.zero_button_logic())
        self.mute_button.clicked.connect(lambda: self.mute_button_logic())
        self.volume_up_button.clicked.connect(lambda: self.volume_up_button_logic())
        self.volume_down_button.clicked.connect(lambda: self.volume_down_button_logic())

    def power_button_logic(self) -> None:
        """
        Method to toggle power and display screen
        """
        if not self.__status:
            self.__status = True
            self.get_channel()
        else:
            self.__status = False
            self.channel_num_label.setVisible(False)
            self.volume_frame.setVisible(False)
            self.screen_label.setPixmap(self.off_screen)

    def channel_num_label_logic(self) -> None:
        """
        Method to retrieve and display number of channel
        """
        if self.__status:
            self.channel_num_label.setVisible(True)
            self.channel_num_label.setText(str(self.__channel))
            self.visibility_timer_channel.start(1500)

    def get_channel(self) -> None:
        """
        Method to retrieve the channel and display channel image
        """
        pixmap_path = 'images/photo' + str(self.__channel) + '.jpg'
        set_channel = QPixmap(pixmap_path)
        self.screen_label.setPixmap(set_channel)
        self.channel_num_label_logic()

    def channel_up_logic(self) -> None:
        """
        Method to move the channel up
        """
        if self.__status:
            self.__channel += 1
            if self.__channel > self.max_channel:
                self.__channel = self.min_channel
            self.get_channel()

    def channel_down_logic(self) -> None:
        """
        Method to move the channel down
        """
        if self.__status:
            self.__channel -= 1
            if self.__channel < self.min_channel:
                self.__channel = self.max_channel
            self.get_channel()

    def zero_button_logic(self) -> None:
        """
        Method to skip to channel 0
        """
        if self.__status:
            self.__channel = 0
            self.get_channel()

    def one_button_logic(self) -> None:
        """
        Method to skip to channel 1
        """
        if self.__status:
            self.__channel = 1
            self.get_channel()

    def two_button_logic(self) -> None:
        """
        Method to skip to channel 2
        """
        if self.__status:
            self.__channel = 2
            self.get_channel()

    def three_button_logic(self) -> None:
        """
        Method to skip to channel 3
        """
        if self.__status:
            self.__channel = 3
            self.get_channel()

    def four_button_logic(self) -> None:
        """
        Method to skip to channel 4
        """
        if self.__status:
            self.__channel = 4
            self.get_channel()

    def five_button_logic(self) -> None:
        """
        Method to skip to channel 5
        """
        if self.__status:
            self.__channel = 5
            self.get_channel()

    def six_button_logic(self) -> None:
        """
        Method to skip to channel 6
        """
        if self.__status:
            self.__channel = 6
            self.get_channel()

    def seven_button_logic(self) -> None:
        """
        Method to skip to channel 7
        """
        if self.__status:
            self.__channel = 7
            self.get_channel()

    def eight_button_logic(self) -> None:
        """
        Method to skip to channel 8
        """
        if self.__status:
            self.__channel = 8
            self.get_channel()

    def nine_button_logic(self) -> None:
        """
        Method to skip to channel 9
        """
        if self.__status:
            self.__channel = 9
            self.get_channel()

    def mute_button_logic(self) -> None:
        """
        Method to toggle mute status and icon
        """
        if self.__status:
            if not self.__muted:
                self.__muted = True
                self.mute_label.setPixmap(self.mute_true)
            else:
                self.__muted = False
                self.mute_label.setPixmap(self.mute_false)
            self.volume_bar_logic()

    def volume_bar_logic(self) -> None:
        """
        Method to retrieve volume and display volume bar
        """
        if self.__status:
            self.volume_frame.setVisible(True)
            if self.__muted:
                self.volume_bar.setValue(0)
            else:
                self.volume_bar.setValue(self.__volume)
            self.visibility_timer_volume.start(1500)

    def volume_up_button_logic(self) -> None:
        """
        Method to turn volume up
        """
        if self.__status:
            self.__volume += 1
            self.__muted = False
            self.mute_label.setPixmap(self.mute_false)
            if self.__volume > self.max_volume:
                self.__volume = self.max_volume
            self.volume_bar_logic()

    def volume_down_button_logic(self) -> None:
        """
        Method to turn volume down
        """
        if self.__status:
            self.__volume -= 1
            self.__muted = False
            self.mute_label.setPixmap(self.mute_false)
            if self.__volume < self.min_volume:
                self.__volume = self.min_volume
            self.volume_bar_logic()



