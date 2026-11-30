<!-- Source: PHP Documentation, php/doc-en, reference/datetime/time/duration/unserialize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Time\Duration::\_\_unserialize

Restores a duration from serialized data

# Description

    void Time\Duration::__unserialize(array $data)

Deserializes the `array` from the `data` parameter into a `Time\Duration` object. This method is called by `unserialize` and is not meant to be called directly.

# Parameters

`data`  
The serialized data as an `array`.

# Return Values

# Errors/Exceptions

If `data` does not describe a valid duration, an Exception is thrown.

# See Also

serialize

unserialize

Magic Methods
