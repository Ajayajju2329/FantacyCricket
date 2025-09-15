from PyQt6.QtWidgets import QMainWindow
from FCmainwindow import Ui_MainWindow
from openteam import Ui_Dialog_ot
from newteam import Ui_Dialog_nt
from saveteam import Ui_Dialog_st
from Evaluateteam import Ui_EvaluateTeam
from PyQt6.QtWidgets import QDialog
import sqlite3
import sys
fc=sqlite3.connect("FantacyCricket.db")


class NewTeam(QDialog):
    def __init__(self):
        super().__init__()
        self.ui_nt=Ui_Dialog_nt()
        self.ui_nt.setupUi(self)
        self.fc=fc
#connect buttons
        self.ui_nt.pushButton_ok.clicked.connect(self.save_name)
        self.ui_nt.pushButton_cancle.clicked.connect(self.cancle_nt)

    def save_name(self,a):
        name = self.ui_nt.lineTeamname.text()
        self.fc.execute("INSERT INTO teams(team_name) VALUES(?);", (name,))
        self.fc.commit()
        self.ui_fc=fantacy_cricket()
        self.ui_fc.enable_all_widgets()
        self.ui_fc.label_teamname.setText(name)
        self.accept()
    def cancle_nt(self):
        self.ui_nt.lable_Entername.clear()

class OpenTeam(QDialog):
    def __init__(self):
        super().__init__()
        self.ui_ot=Ui_Dialog_ot()
        self.ui_ot.setupUi(self)
        self.fc=fc
        #connect buttons
class SaveTeam(QDialog):
    def __init__(self):
        super().__init__()
        self.ui_st=Ui_Dialog_st()
        self.ui_st.setupUi(self)
        self.fc =fc
        #connect buttons
class EvaluateTeam(QDialog):
    def __init__(self):
        super().__init__()
        self.ut_et=Ui_EvaluateTeam()
        self.ut_et.setupUi(self)
        self.fc=fc
        #connect buttons






#************Main Window***************
class fantacy_cricket(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui_fc=Ui_MainWindow()
        self.ui_fc.setupUi(self)
        self.fc=fc
        #************connect Toolbar**********
        self.ui_fc.actionNew_Team.triggered.connect(self.set_new_team)
        self.ui_fc.actionOpen_Team.triggered.connect(self.open_team)
        self.ui_fc.actionSave_Team.triggered.connect(self.save_team)
        self.ui_fc.actionEvaluate_Score.triggered.connect(self.evaluate_team)
        #*************enable/disable widgets**************
    def enable_all_widgets(self):
        self.ui_fc.groupBox_YS.setEnabled(True)
        self.ui_fc.widget_fc1.setEnabled(True)
        #*********lineEdit*****************

    def set_new_team(self):
        self. dialog=NewTeam()
        self.dialog.exec()
    def open_team(self):
        dialog=OpenTeam()
        dialog.exec()
    def save_team(self):
        dialog=SaveTeam()
        dialog.exec()
    def evaluate_team(self):
        dialog=EvaluateTeam()
        dialog.exec()

if __name__== "__main__"  :
     from PyQt6.QtWidgets import QApplication
     import sys
     app=QApplication(sys.argv)
     mainwindow=fantacy_cricket()
     mainwindow.show()
     sys.exit(app.exec())