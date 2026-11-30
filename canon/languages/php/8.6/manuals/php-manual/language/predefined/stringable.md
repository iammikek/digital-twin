<!-- Source: PHP Documentation, php/doc-en, language/predefined/stringable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The Stringable interface denotes a class as having a [\_\_toString()](#object.tostring) method. Unlike most interfaces, Stringable is implicitly present on any class that has the magic [\_\_toString()](#object.tostring) method defined, although it can and should be declared explicitly.

</div>

<div data-wrapper="1" role="class">

Its primary value is to allow functions to type check against the union type `string|Stringable` to accept either a string primitive or an object that can be cast to a string.

</div>

# Interface synopsis

<div data-wrapper="1" role="class">

Stringable

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Stringable Examples

<div id="stringable.basic-example" class="example" role="class">

<div class="title">

Basic Stringable Usage

</div>

This uses [constructor property promotion](#language.oop5.decon.constructor.promotion).

```
<?php
class IPv4Address implements Stringable {
    public function __construct(
        private string $oct1,
        private string $oct2,
        private string $oct3,
        private string $oct4,
    ) {}

    public function __toString(): string {
        return "$this->oct1.$this->oct2.$this->oct3.$this->oct4";
    }
}

function showStuff(string|Stringable $value) {
    // For a Stringable, this will implicitly call __toString().
    print $value;
}

$ip = new IPv4Address('123', '234', '42', '9');

showStuff($ip);
?>

     
```

    123.234.42.9

         

</div>
