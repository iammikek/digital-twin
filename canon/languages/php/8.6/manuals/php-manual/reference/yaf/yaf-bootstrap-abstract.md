<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf-bootstrap-abstract.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Bootstrap is a mechanism used to do some initial config before a Application run.

</div>

<div data-wrapper="1" role="class">

User may define their own Bootstrap class by inheriting `Yaf_Bootstrap_Abstract`

</div>

<div data-wrapper="1" role="class">

Any method declared in Bootstrap class with leading "\_init", will be called by Yaf_Application::bootstrap one by one according to their defined order.

</div>

# Examples

<div class="example" role="class">

<div class="title">

Bootstrap example

</div>

```
<?php
   /* bootstrap class should be defined under ./application/Bootstrap.php */
   class Bootstrap extends Yaf_Bootstrap_Abstract {
        public function _initConfig(Yaf_Dispatcher $dispatcher) {
            var_dump(__METHOD__);
        }
        public function _initPlugin(Yaf_Dispatcher $dispatcher) {
            var_dump(__METHOD__);
        }
   }

   $config = array(
       "application" => array(
           "directory" => dirname(__FILE__) . "/application/",
       ),
   );
 
   $app = new Yaf_Application($config);
   $app->bootstrap();
?>

   
```

    string(22) "Bootstrap::_initConfig"
    string(22) "Bootstrap::_initPlugin"

       

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Yaf_Bootstrap_Abstract

</div>

<div data-wrapper="1" role="class">

abstract

</div>

<div data-wrapper="1" role="class">

Yaf_Bootstrap_Abstract

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>
