<!-- Source: PHP Documentation, php/doc-en, reference/oauth/oauth/setrequestengine.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OAuth::setRequestEngine

The setRequestEngine purpose

# Description

    void OAuth::setRequestEngine(int $reqengine)

Sets the Request Engine, that will be sending the HTTP requests.

# Parameters

`reqengine`  
The desired request engine. Set to `OAUTH_REQENGINE_STREAMS` to use PHP Streams, or `OAUTH_REQENGINE_CURL` to use [Curl](#book.curl).

# Return Values

# Errors/Exceptions

Emits an `OAuthException` exception if an invalid request engine is chosen.

# Examples

<div class="example">

<div class="title">

`OAuth::setRequestEngine` example

</div>

```
<?php
$consumer = new OAuth();

$consumer->setRequestEngine(OAUTH_REQENGINE_STREAMS);
?>

   
```

</div>

# See Also

Curl

PHP streams

OAuthException
