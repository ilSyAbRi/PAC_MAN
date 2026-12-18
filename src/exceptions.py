class ConfigError(Exception):
    "Config Error"

class ConfigFileError(ConfigError):
    "File reading errors"

class ConfigFormatError(ConfigError):
    "Json Format Invalid"

class ConfigValidationError(ConfigError):
    "Config Data Invalid"
