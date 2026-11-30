<!-- Source: PHP Documentation, php/doc-en, reference/com/compersisthelper/getmaxstreamsize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

COMPersistHelper::GetMaxStreamSize

Get maximum stream size

# Description

    int COMPersistHelper::GetMaxStreamSize()

Retrieves the size of the stream (in bytes) needed to save the object.

# Parameters

# Return Values

Returns the size of the stream (in bytes) needed to save the object.

# Errors/Exceptions

A `com_exception` is thrown if the associated object does neither implement the COM interface IPersistStream nor IPersistStreamInit, or when calling the IPersistStream::GetSizeMax method failed.
