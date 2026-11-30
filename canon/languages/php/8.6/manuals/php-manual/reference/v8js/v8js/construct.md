<!-- Source: PHP Documentation, php/doc-en, reference/v8js/v8js/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

V8Js::\_\_construct

Construct a new

V8Js

object

# Description

public

V8Js::\_\_construct

string

object_name

"PHP"

array

variables

array()

array

extensions

array()

bool

report_uncaught_exceptions

true

Constructs a new `V8Js` object.

# Parameters

`object_name`  
The name of the object passed to Javascript.

`variables`  
Map of PHP variables that will be available in Javascript. Must be an associative `array` in format `array("name-for-js" => "name-of-php-variable")`. Defaults to empty array.

`extensions`  
List of extensions registered using `V8Js::registerExtension` which should be available in the Javascript context of the created `V8Js` object.

> [!NOTE]
> Extensions registered to be enabled automatically do not need to be listed in this array. Also if an extension has dependencies, those dependencies can be omitted as well. Defaults to empty array.

`report_uncaught_exceptions`  
Controls whether uncaught Javascript exceptions are reported immediately or not. Defaults to `true`. If set to `false` the uncaught exception can be accessed using `V8Js::getPendingException`.
