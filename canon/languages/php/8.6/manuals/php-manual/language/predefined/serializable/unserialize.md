<!-- Source: PHP Documentation, php/doc-en, language/predefined/serializable/unserialize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Serializable::unserialize

Constructs the object

# Description

    void Serializable::unserialize(string $data)

Called during unserialization of the object.

> [!NOTE]
> This method acts as the [constructor](#language.oop5.decon.constructor) of the object. The [\_\_construct()](#object.construct) method will *not* be called after this method.

# Parameters

`data`  
The string representation of the object.

# Return Values

The return value from this method is ignored.

# See Also

[\_\_wakeup()](#object.wakeup), [\_\_unserialize()](#object.unserialize)
