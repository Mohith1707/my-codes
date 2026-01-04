import logging


def test_loggingdemo():
    logger = logging.getLogger(__name__)
    fileHandler = logging.FileHandler('logfile.log')
    formatter = logging.Formatter("%(asctime)s : %(levelname)s : %(name)s: %(message)s")
    fileHandler.setFormatter(formatter)

    logger.addHandler(fileHandler)

    logger.setLevel(logging.DEBUG)
    logger.debug("A debug statement will be executed")
    logger.info("information log")
    logger.warning("It is a warning log")
    logger.error("it is an error log")
    logger.critical("log which blocks the scenario")
