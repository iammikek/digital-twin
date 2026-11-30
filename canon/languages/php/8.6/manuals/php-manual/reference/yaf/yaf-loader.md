<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf-loader.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`Yaf_Loader` introduces a comprehensive autoloading solution for Yaf.

</div>

<div data-wrapper="1" role="class">

The first time an instance of `Yaf_Application` is retrieved, `Yaf_Loader` will instance a singleton, and registers itself with spl_autoload. You retrieve an instance using the Yaf_Loader::getInstance

</div>

<div data-wrapper="1" role="class">

`Yaf_Loader` attempt to load a class only one shot, if failed, depend on [yaf.use_spl_autoload](#ini.yaf.use-spl-autoload), if this config is On Yaf_Loader::autoload will return `false`, thus give the chance to other autoload function. if it is Off (by default), Yaf_Loader::autoload will return `true`, and more important is that a very useful warning will be triggered (very useful to find out why a class could not be loaded).

</div>

> [!NOTE]
> Please keep yaf.use_spl_autoload Off unless there is some library have their own autoload mechanism and impossible to rewrite it.

<div data-wrapper="1" role="class">

By default, `Yaf_Loader` assume all library (class defined script) store in the [global library directory](#ini.yaf.library), which is defined in the php.ini(yaf.library).

</div>

<div data-wrapper="1" role="class">

If you want `Yaf_Loader` search some classes(libraries) in the [local class directory](#yaf-loader.props.library)(which is defined in application.ini, and by default, it is [application.directory](#configuration.yaf.directory) . "/library"), you should register the class prefix using the Yaf_Loader::registerLocalNameSpace

</div>

<div data-wrapper="1" role="class">

Let's see some examples(assuming APPLICATION_PATH is [application.directory](#configuration.yaf.directory)):

</div>

<div class="example" role="class">

<div class="title">

Config example

</div>

```
// Assuming the following configure in php.ini:
yaf.library = "/global_dir"

//Assuming the following configure in application.ini
application.library = APPLICATION_PATH "/library"

     
```

</div>

<div data-wrapper="1" role="class">

Assuming the following local name space is registered:

</div>

<div class="example" role="class">

<div class="title">

Register localnamespace

</div>

```
<?php
class Bootstrap extends Yaf_Bootstrap_Abstract{
     public function _initLoader($dispatcher) {
          Yaf_Loader::getInstance()->registerLocalNameSpace(array("Foo", "Bar"));
     }
}
?>

     
```

</div>

<div data-wrapper="1" role="class">

Then the autoload examples:

</div>

<div class="example" role="class">

<div class="title">

Load class example

</div>

```
class Foo_Bar_Test =>
  // APPLICATION_PATH/library/Foo/Bar/Test.php
  
class GLO_Name  =>
  // /global_dir/Glo/Name.php
 
class BarNon_Test
  // /global_dir/Barnon/Test.php

      
```

</div>

<div class="example" role="class">

<div class="title">

Load namespace class example

</div>

```
class \Foo\Bar\Dummy =>
   // APPLICATION_PATH/library/Foo/Bar/Dummy.php

class \FooBar\Bar\Dummy =>
   // /global_dir/FooBar/Bar/Dummy.php

    
```

</div>

<div data-wrapper="1" role="class">

You may noticed that all the folder with the first letter capitalized, you can make them lowercase by set [yaf.lowcase_path](#ini.yaf.lowcase-path) = On in php.ini

</div>

<div data-wrapper="1" role="class">

`Yaf_Loader` is also designed to load the MVC classes, and the rule is:

</div>

<div class="example" role="class">

<div class="title">

MVC class loading example

</div>

```
Controller Classes =>
// APPLICATION_PATH/controllers/

Model Classes =>
// APPLICATION_PATH/models/

Plugin Classes =>
// APPLICATION_PATH/plugins/

    
```

</div>

<div data-wrapper="1" role="class">

Yaf identify a class's suffix(this is by default, you can also change to the prefix by change the configure [yaf.name_suffix](#ini.yaf.name-suffix)) to decide whether it is a MVC class:

</div>

<div class="example" role="class">

<div class="title">

MVC class distinctions

</div>

```
Controller Classes =>
    // ***Controller

Model Classes =>
    // ***Model

Plugin Classes =>
    // ***Plugin

   
```

</div>

<div data-wrapper="1" role="class">

some examples:

</div>

<div class="example" role="class">

<div class="title">

MVC loading example

</div>

```
class IndexController
    // APPLICATION_PATH/controllers/Index.php

class DataModel =>
   // APPLICATION_PATH/models/Data.php

class DummyPlugin =>
  // APPLICATION_PATH/plugins/Dummy.php

class A_B_TestModel =>
  // APPLICATION_PATH/models/A/B/Test.php

    
```

</div>

> [!NOTE]
> As of 2.1.18, Yaf supports Controllers autoloading for user script side, (which means the autoloading triggered by user php script, eg: access a controller static property in Bootstrap or Plugins), but autoloader only try to locate controller class script under the default module folder, which is "APPLICATION_PATH/controllers/".

<div data-wrapper="1" role="class">

also, the directory will be affected by [yaf.lowcase_path](#ini.yaf.lowcase-path).

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Yaf_Loader

</div>

<div data-wrapper="1" role="class">

Yaf_Loader

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_local_ns

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_library

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_global_library

</div>

<div data-wrapper="1" role="class">

static

</div>

<div data-wrapper="1" role="class">

\_instance

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`_local_ns`  

`_library`  
By default, this value is [application.directory](#configuration.yaf.directory) . "/library", you can change this either in the application.ini(application.library) or call to Yaf_Loader::setLibraryPath

`_global_library`  

`_instance`  

</div>
