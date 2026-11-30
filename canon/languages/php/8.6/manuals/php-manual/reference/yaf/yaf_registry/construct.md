<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_registry/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Registry::\_\_construct

Constructor of Yaf_Registry

# Description

private

Yaf_Registry::\_\_construct

The constructor is private: `Yaf_Registry` implements the singleton pattern and cannot be instantiated directly. Use the static methods to read and write registry entries.

# Parameters

# Return Values

No value is returned.

# Examples

<div class="example">

<div class="title">

Yaf_Registry::\_\_construct example

</div>

The constructor is private, so direct instantiation is rejected:

```
<?php
$registry = new Yaf_Registry();
?>

   
```

    PHP Fatal error:  Uncaught Error: Call to private Yaf_Registry::__construct() from invalid context

       

</div>

<div class="example">

<div class="title">

Using `Yaf_Registry` through its static methods

</div>

```
<?php
Yaf_Registry::set("version", Yaf_Application::app()->getConfig()->application->version);
var_dump(Yaf_Registry::get("version"));
?>

   
```

    string(7) "1.0.0.1"

       

</div>

# See Also

Yaf_Registry::set

Yaf_Registry::get

Yaf_Registry::has
