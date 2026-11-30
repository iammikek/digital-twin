<!-- Source: PHP Documentation, php/doc-en, reference/stomp/stomp/readframe.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Stomp::readFrame

stomp_read_frame

Reads the next frame

# Description

(method):

    stompframe Stomp::readFrame([string $class_name = "stompFrame"])

:

    array stomp_read_frame(resource $link)

Reads the next frame. It is possible to instantiate an object of a specific class, and pass parameters to that class's constructor.

# Parameters

`class_name`  
The name of the class to instantiate. If not specified, a stompFrame object is returned.

# Return Values

# Changelog

| Version          | Description                       |
|------------------|-----------------------------------|
| PECL stomp 0.4.0 | `class_name` parameter was added. |

# Examples

<div class="example">

<div class="title">

</div>

```
<?php

/* connection */
try {
    $stomp = new Stomp('tcp://localhost:61613');
} catch(StompException $e) {
    die('Connection failed: ' . $e->getMessage());
}

/* subscribe to messages from the queue 'foo' */
$stomp->subscribe('/queue/foo');

/* read a frame */
var_dump($stomp->readFrame());

/* close connection */
unset($stomp);

?>

    
```

    object(StompFrame)#2 (3) {
      ["command"]=>
      string(7) "MESSAGE"
      ["headers"]=>
      array(5) {
        ["message-id"]=>
        string(41) "ID:php.net-55293-1257226743606-4:2:-1:1:1"
        ["destination"]=>
        string(10) "/queue/foo"
        ["timestamp"]=>
        string(13) "1257226805828"
        ["expires"]=>
        string(1) "0"
        ["priority"]=>
        string(1) "0"
      }
      ["body"]=>
      string(3) "bar"
    }

       

</div>

<div class="example">

<div class="title">

</div>

```
<?php

/* connection */
$link = stomp_connect('ssl://localhost:61612');

/* check connection */
if (!$link) {
    die('Connection failed: ' . stomp_connect_error());
}

/* subscribe to messages from the queue 'foo' */
stomp_subscribe($link, '/queue/foo');

/* read a frame */
$frame = stomp_read_frame($link);

/* close connection */
stomp_close($link);

?>

    
```

    array(3) {
      ["command"]=>
      string(7) "MESSAGE"
      ["body"]=>
      string(3) "bar"
      ["headers"]=>
      array(6) {
        ["transaction"]=>
        string(2) "t1"
        ["message-id"]=>
        string(41) "ID:php.net-55293-1257226743606-4:3:-1:1:1"
        ["destination"]=>
        string(10) "/queue/foo"
        ["timestamp"]=>
        string(13) "1257227037059"
        ["expires"]=>
        string(1) "0"
        ["priority"]=>
        string(1) "0"
      }
    }

       

</div>
