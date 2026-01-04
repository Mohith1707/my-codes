import pytest

from pytests.BaseClass import BaseClass


@pytest.mark.usefixtures("dataload")
class TestExample(BaseClass):

    def test_editProfile(self,dataload):
        log = self.test_loggingdemo()
        log.info(dataload[0])
        log.info(dataload[1])
