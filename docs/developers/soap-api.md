# SOAP WSDL Service

Domail provides an enterprise SOAP WSDL endpoint for integration with enterprise architectures, ERP systems (SAP, Oracle, Microsoft Dynamics), and ESBs that leverage XML/SOAP contracts.

- **WSDL Endpoint**: `https://<tenant>.cloud.domail.io/ws/domail-input-ws/domail-input-ws-wsdl.wsdl`
- **Service Endpoint**: `https://<tenant>.cloud.domail.io/ws/domail-input-ws`
- **Protocol**: SOAP 1.1 / SOAP 1.2 over HTTPS

---

## 1. WSDL Service Definition

The service exposes the `emailSend` operation:

```xml
<definitions name="DomailInputWsService"
    targetNamespace="http://ws.input.domail.io/"
    xmlns="http://schemas.xmlsoap.org/wsdl/"
    xmlns:soap="http://schemas.xmlsoap.org/wsdl/soap/"
    xmlns:tns="http://ws.input.domail.io/">

    <!-- Types, Messages, PortType, and Binding declarations -->
</definitions>
```

---

## 2. SOAP Request Example (`emailSend`)

```xml
POST /ws/domail-input-ws HTTP/1.1
Host: example.cloud.domail.io
Content-Type: text/xml; charset=utf-8
SOAPAction: "emailSend"

<soapenv:Envelope xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/"
                  xmlns:ws="http://ws.input.domail.io/">
   <soapenv:Header/>
   <soapenv:Body>
      <ws:emailSend>
         <ws:request>
            <ws:scenario>Invoice_Notification</ws:scenario>
            <ws:recipient>accounting@example.com</ws:recipient>
            <ws:subject>Invoice 2026-0042</ws:subject>
            <ws:html><![CDATA[<h1>Invoice</h1><p>Please find attached your invoice.</p>]]></ws:html>
         </ws:request>
      </ws:emailSend>
   </soapenv:Body>
</soapenv:Envelope>
```

---

## 3. SOAP Response Example

```xml
HTTP/1.1 200 OK
Content-Type: text/xml; charset=utf-8

<soapenv:Envelope xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/">
   <soapenv:Body>
      <ws:emailSendResponse xmlns:ws="http://ws.input.domail.io/">
         <ws:return>
            <ws:id>892016</ws:id>
            <ws:status>ACCEPTED</ws:status>
            <ws:timestamp>2026-11-26T07:20:00Z</ws:timestamp>
         </ws:return>
      </ws:emailSendResponse>
   </soapenv:Body>
</soapenv:Envelope>
```

---

## Client Generation

### Java (wsimport / cxf-codegen-plugin)
Generate strongly typed client stubs using Apache CXF or Maven JAX-WS:
```bash
mvn org.codehaus.mojo:jaxws-maven-plugin:wsimport
```

### .NET (dotnet-svcutil)
Generate C# proxy classes using Microsoft WCF tools:
```bash
dotnet tool install --global dotnet-svcutil
dotnet-svcutil https://example.cloud.domail.io/ws/domail-input-ws/domail-input-ws-wsdl.wsdl
```
