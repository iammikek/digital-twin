<!-- Source: PHP Documentation, php/doc-en, reference/spl/callbackfilteriterator/accept.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CallbackFilterIterator::accept

Calls the callback with the current value, the current key and the inner iterator as arguments

# Description

    bool CallbackFilterIterator::accept()

This method calls the callback with the current value, current key and the inner iterator.

The callback is expected to return `true` if the current item is to be accepted, or `false` otherwise.

# Parameters

# Return Values

Returns `true` to accept the current item, or `false` otherwise.

# See Also

[CallbackFilterIterator Examples](#callbackfilteriterator.examples), CallbackFilterIterator::\_\_construct
