<!-- Source: PHP Documentation, php/doc-en, reference/com/compersisthelper/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

COMPersistHelper::\_\_construct

Construct a COMPersistHelper object

# Description

<div data-wrapper="1" role="COMPersistHelper">

public

</div>

<div data-wrapper="1" role="COMPersistHelper">

COMPersistHelper::\_\_construct

</div>

<div data-wrapper="1" role="COMPersistHelper">

variant

</div>

<div data-wrapper="1" role="COMPersistHelper">

null

</div>

<div data-wrapper="1" role="COMPersistHelper">

variant

</div>

<div data-wrapper="1" role="COMPersistHelper">

null

</div>

Constructs a persistence helper object, usually associated with a `variant`.

# Parameters

`variant`  
A COM object which implements IDispatch. To be able to successfully call any of `COMPersistHelper`'s methods, the object has to implement IPersistFile, IPersistStream and/or IPersistStreamInit.

Passing `null` as `variant` is only useful if the object is to be loaded from a stream by calling COMPersistHelper::LoadFromStream.
