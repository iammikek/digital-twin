<!-- Source: PHP Documentation, php/doc-en, reference/com/compersisthelper/loadfromstream.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

COMPersistHelper::LoadFromStream

Load object from stream

# Description

    bool COMPersistHelper::LoadFromStream(resource $stream)

Initializes an object from the stream where it was saved previously.

# Parameters

`stream`  
The stream `resource` from which to load the object.

# Return Values

# Errors/Exceptions

A `com_exception` is thrown if the associated object does not implement the COM interface IPersistStream, or when calling the IPersistStream::Load method failed.
