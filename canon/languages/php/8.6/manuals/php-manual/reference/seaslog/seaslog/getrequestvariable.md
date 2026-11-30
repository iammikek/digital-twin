<!-- Source: PHP Documentation, php/doc-en, reference/seaslog/seaslog/getrequestvariable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SeasLog::getRequestVariable

Get SeasLog request variable

# Description

    bool SeasLog::getRequestVariable(int $key)

Get SeasLog request variable.

# Parameters

`key`  
Constant int. [SEASLOG_REQUEST_VARIABLE_DOMAIN_PORT](#constant.seaslog-request-variable-domain-port), [SEASLOG_REQUEST_VARIABLE_REQUEST_URI](#constant.seaslog-request-variable-request-uri), [SEASLOG_REQUEST_VARIABLE_REQUEST_METHOD](#constant.seaslog-request-variable-request-method), [SEASLOG_REQUEST_VARIABLE_CLIENT_IP](#constant.seaslog-request-variable-client-ip)

# Return Values

Return request variable value on set success.

# Examples

<div class="example">

<div class="title">

SeasLog::getRequestVariable example

</div>

```
<?php

$sDomainPort = 'domain:port';
$sRequestUri = 'uri';
$sRequestMethod = 'method';
$sClientIp = 'client_ip';

$iErrorKey = 1000;

$oSeasLog = new SeasLog();

var_dump($oSeasLog->setRequestVariable(SEASLOG_REQUEST_VARIABLE_DOMAIN_PORT, $sDomainPort));
var_dump($oSeasLog->setRequestVariable(SEASLOG_REQUEST_VARIABLE_REQUEST_URI, $sRequestUri));
var_dump($oSeasLog->setRequestVariable(SEASLOG_REQUEST_VARIABLE_REQUEST_METHOD, $sRequestMethod));
var_dump($oSeasLog->setRequestVariable(SEASLOG_REQUEST_VARIABLE_CLIENT_IP, $sClientIp));

var_dump($oSeasLog->setRequestVariable($iErrorKey,NULL));

var_dump($oSeasLog->getRequestVariable(SEASLOG_REQUEST_VARIABLE_DOMAIN_PORT) == $sDomainPort);
var_dump($oSeasLog->getRequestVariable(SEASLOG_REQUEST_VARIABLE_REQUEST_URI) == $sRequestUri);
var_dump($oSeasLog->getRequestVariable(SEASLOG_REQUEST_VARIABLE_REQUEST_METHOD) == $sRequestMethod);
var_dump($oSeasLog->getRequestVariable(SEASLOG_REQUEST_VARIABLE_CLIENT_IP) == $sClientIp);

var_dump($oSeasLog->getRequestVariable($iErrorKey));

?>

   
```

    bool(true)
    bool(true)
    bool(true)
    bool(true)
    bool(false)
    bool(true)
    bool(true)
    bool(true)
    bool(true)
    bool(false)


       

</div>

# See Also

SeasLog::setRequestVariable
