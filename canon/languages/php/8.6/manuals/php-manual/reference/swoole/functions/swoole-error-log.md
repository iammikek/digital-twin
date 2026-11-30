<!-- Source: PHP Documentation, php/doc-en, reference/swoole/functions/swoole-error-log.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

swoole_error_log

Output error messages to the log

# Description

    void swoole_error_log(int $level, string $msg)

Output error messages to the log.

# Parameters

`level`  
Log Level, constants can be used: `SWOOLE_LOG_DEBUG`, `SWOOLE_LOG_TRACE`, `SWOOLE_LOG_INFO`, `SWOOLE_LOG_NOTICE`, `SWOOLE_LOG_WARNING`, `SWOOLE_LOG_ERROR`, `SWOOLE_LOG_NONE`

`msg`  
Message content to be written to the log.

# Return Values
