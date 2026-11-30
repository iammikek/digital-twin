<!-- Source: PHP Documentation, php/doc-en, reference/seaslog/seaslog/log.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SeasLog::log

The Common Record Log Function

# Description

    bool SeasLog::log(string $level, [string $message], [array $content], [string $logger])

The Common Record Log Function.

# Parameters

`level`  
Can use level in: [SEASLOG_DEBUG](#constant.seaslog-debug), [SEASLOG_INFO](#constant.seaslog-info), [SEASLOG_NOTICE](#constant.seaslog-notice), [SEASLOG_WARNING](#constant.seaslog-warning), [SEASLOG_ERROR](#constant.seaslog-error), [SEASLOG_CRITICAL](#constant.seaslog-critical), [SEASLOG_ALERT](#constant.seaslog-alert), [SEASLOG_EMERGENCY](#constant.seaslog-emergency) Or you can create a new level self-help.

`message`  
The log message.

`content`  
The \`message\` contain placeholders which implementors replace with values from content array. Sush as \`message\` is \`log info from {NAME}\` and \`content\` is \`array('NAME' =\> neeke)\`, the log information will \`log info from neeke\`.

`logger`  
The \`logger\` cased by the third param would be used right this right now, like a temp logger, when the function SeasLog::setLogger() called in pre content. If \`logger\` NULL or "", SeasLog will use lastest logger setted by SeasLog::setLogger.

# Return Values

Return TRUE on record log information success, FALSE on failure.

# Examples

<div class="example">

<div class="title">

`SeasLog::log` example

</div>

```
<?php

var_dump(SeasLog::log(SEASLOG_INFO,'info log'));
var_dump(SeasLog::getBuffer());

//create a new level self-help.
var_dump(SeasLog::log('MySelfLevel','info log'));
var_dump(SeasLog::getBuffer());

//with `content`
var_dump(SeasLog::log('MySelfLevel','info log {NAME}',array('NAME' => 'neeke')));
var_dump(SeasLog::getBuffer());

//with `logger`
var_dump(SeasLog::log('MySelfLevel','info log {NAME}',array('NAME' => 'neeke'),'tmp_logger'));
var_dump(SeasLog::getBuffer());


?>

   
```

    bool(true)
    array(1) {
      ["/var/log/www/default/20180707.log"]=>
      array(1) {
        [0]=>
        string(79) "2018-07-07 11:12:37 | INFO | 72427 | 5b402fa56a2ea | 1530933157.436 | info log
    "
      }
    }

    bool(true)
    array(1) {
      ["/var/log/www/default/20180707.log"]=>
      array(1) {
        [0]=>
        string(86) "2018-07-07 11:13:59 | MySelfLevel | 72470 | 5b402ff781c5e | 1530933239.532 | info log
    "
      }
    }

    bool(true)
    array(1) {
      ["/var/log/www/tmp_logger/20180707.log"]=>
      array(1) {
        [0]=>
        string(92) "2018-07-07 11:28:12 | MySelfLevel | 72833 | 5b40334ce6a2f | 1530934092.946 | info log neeke
    "
      }
    }

    bool(true)
    array(1) {
      ["/var/log/www/default/20180707.log"]=>
      array(1) {
        [0]=>
        string(86) "2018-07-07 11:20:12 | INFO | 72616 | 5b40316c3641e | 1530933612.222 | info log neeke
    "
      }
    }

       

</div>

# See Also

seaslog.default_template

SeasLog::debug

SeasLog::info

SeasLog::notice

SeasLog::warning

SeasLog::error

SeasLog::critical

SeasLog::alert

SeasLog::emergency
