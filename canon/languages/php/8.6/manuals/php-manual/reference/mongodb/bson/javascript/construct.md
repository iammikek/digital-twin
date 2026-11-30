<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/javascript/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Javascript::\_\_construct

Construct a new Javascript

# Description

    MongoDB\BSON\Javascript::__construct(string $code, [array $scope = null])

# Parameters

`code` (`string`)  
Javascript code.

`scope` (`arrayobject`)  
Javascript scope.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\InvalidArgumentException

if

code

contains null bytes.

# Changelog

| Version | Description |
|----|----|
| PECL mongodb 1.2.0 | `MongoDB\Driver\Exception\InvalidArgumentException` is thrown if `code` contains null bytes. Previously, values would be truncated at the first null byte. |

# Examples

<div class="example">

<div class="title">

`MongoDB\BSON\Javascript::__construct` example

</div>

```
<?php

$code = new MongoDB\BSON\Javascript('function() { return 1; }');
var_dump($code);

$codews = new MongoDB\BSON\Javascript('function() { return foo; }', ['foo' => 'bar']);
var_dump($codews);

?>

   
```

    object(MongoDB\BSON\Javascript)#1 (2) {
      ["javascript"]=>
      string(24) "function() { return 1; }"
      ["scope"]=>
      object(stdClass)#2 (0) {
      }
    }
    object(MongoDB\BSON\Javascript)#2 (2) {
      ["javascript"]=>
      string(26) "function() { return foo; }"
      ["scope"]=>
      object(stdClass)#1 (1) {
        ["foo"]=>
        string(3) "bar"
      }
    }

       

</div>

# See Also

BSON Types
