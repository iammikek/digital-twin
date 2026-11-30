<!-- Source: PHP Documentation, php/doc-en, reference/com/dotnet.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The dotnet class allows you to instantiate a class from a .Net assembly and call its methods and access its properties, if the class and the methods and properties are [visible to COM](https://docs.microsoft.com/dotnet/api/system.runtime.interopservices.comvisibleattribute).

</div>

<div data-wrapper="1" role="class">

Neither instantiating static classes nor calling static methods is supported. Instantiating generic classes such as `System.Collections.Generic.List` is not supported either.

</div>

<div data-wrapper="1" role="class">

Some .Net classes do not implement IDispatch, so while they can be instantiated, calling methods or accessing properties on these classes is not supported.

</div>

> [!NOTE]
> You need to install the .Net runtime on your web server to take advantage of this feature.

> [!NOTE]
> Prior to PHP 8.0.0, .Net framework 4.0 and later were not supported by the `dotnet` class. If assemblies had been registered with `regasm.exe`, the classes could be instantiated as `com` objects, though. As of PHP 8.0.0, .Net framework 4.0 and later are supported via the `php.ini` directive [com.dotnet_version](#ini.com.dotnet-version).

# Class synopsis

<div data-wrapper="1" role="class">

dotnet

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

variant

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Overloaded Methods

<div data-wrapper="1" role="class">

The returned object is an overloaded object, which means that PHP does not see any fixed methods as it does with regular classes; instead, any property or method accesses are passed through to COM and from there to DOTNET. In other words, the .Net object is mapped through the COM interoperability layer provided by the .Net runtime.

</div>

<div data-wrapper="1" role="class">

Once you have created a dotnet object, PHP treats it identically to any other COM object; all the same rules apply.

</div>

# dotnet examples

<div id="example.dotnet" class="example" role="class">

<div class="title">

dotnet example

</div>

```
<?php
$stack = new dotnet("mscorlib", "System.Collections.Stack");
$stack->Push(".Net");
$stack->Push("Hello ");
echo $stack->Pop() . $stack->Pop();
?>

     
```

</div>
