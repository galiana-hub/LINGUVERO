# LINGUVERO
-keep class com.linguvero.app.ai.** { *; }
-keep class org.codeshipping.llamakotlin.** { *; }

# Kotlinx serialization
-keepattributes *Annotation*, InnerClasses
-dontnote kotlinx.serialization.**
-keepclassmembers class kotlinx.serialization.json.** {
    *** Companion;
}
-keepclasseswithmembers class kotlinx.serialization.json.** {
    kotlinx.serialization.KSerializer serializer(...);
}
-keep,includedescriptorclasses class com.linguvero.app.**$$serializer { *; }
-keepclassmembers class com.linguvero.app.** {
    *** Companion;
}
-keepclasseswithmembers class com.linguvero.app.** {
    kotlinx.serialization.KSerializer serializer(...);
}
