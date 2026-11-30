<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz-set-property.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_set_property

Sets value of existing class or instance property

# Description

    void uopz_set_property(string $class, string $property, mixed $value)

    void uopz_set_property(object $instance, string $property, mixed $value)

Sets the value of an existing static class property, if `class` is given, or the value of an instance property (regardless whether the instance property already exists), if `instance` is given.

# Parameters

`class`  
The name of the class.

`instance`  
The object instance.

`property`  
The name of the property.

`value`  
The value to assign to the property.

# Return Values

# Examples

<div id="uopz-set-property.example.basic" class="example">

<div class="title">

Basic `uopz_set_property` Usage

</div>

```
<?php
class Foo {
   private static $staticBar;
   private $bar;
   public static function testStaticBar() {
      return self::$staticBar;
   }
   public function testBar() {
      return $this->bar;
   }
}
$foo = new Foo;
uopz_set_property('Foo', 'staticBar', 10);
uopz_set_property($foo, 'bar', 100);
var_dump(Foo::testStaticBar());
var_dump($foo->testBar());
?>

   
```

    int(10)


       

</div>

# See Also

uopz_get_property
