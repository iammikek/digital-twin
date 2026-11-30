<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf-application.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`Yaf_Application` provides a bootstrapping facility for applications which provides reusable resources, common- and module-based bootstrap classes and dependency checking.

</div>

> [!NOTE]
> `Yaf_Application` implements the singleton pattern, and `Yaf_Application` can not be serialized or unserialized, which will cause problems when you try to use PHPUnit to write some test cases for Yaf.
>
> You may use the `@backupGlobals` annotation of PHPUnit to control the backup and restore operations for global variables, thus solving this problem.

# Class synopsis

<div data-wrapper="1" role="class">

Yaf_Application

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

Yaf_Application

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

config

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

dispatcher

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

static

</div>

<div data-wrapper="1" role="class">

\_app

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_modules

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_running

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_environ

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_err_no

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_err_msg

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`config`  
The application configuration object.

`dispatcher`  
The `Yaf_Dispatcher` instance used by this application.

`_app`  
Static reference to the single running application instance.

`_modules`  
The list of registered module names, parsed from [application.modules](#configuration.yaf.modules).

`_running`  
Whether the application is currently running.

`_environ`  
The environment name of the application, defaults to `"product"`.

`_err_no`  
The code of the last error, one of the [YAF_ERR\_\*](#yaf.constants) constants.

`_err_msg`  
The message of the last error.

</div>
