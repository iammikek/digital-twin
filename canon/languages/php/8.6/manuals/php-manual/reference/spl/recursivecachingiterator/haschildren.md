<!-- Source: PHP Documentation, php/doc-en, reference/spl/recursivecachingiterator/haschildren.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RecursiveCachingIterator::hasChildren

Check whether the current element of the inner iterator has children

# Description

    bool RecursiveCachingIterator::hasChildren()

Checks whether the current element has children. The inner iterator is asked when the iterator moves to the element, so this method returns the result that was stored at that time.

# Parameters

# Return Values

Returns `true` if the current element has children, `false` otherwise.

# See Also

RecursiveCachingIterator::getChildren

RecursiveIterator::hasChildren
