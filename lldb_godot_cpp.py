"""
LLDB module for pretty-formatting godot-cpp Variant types.

Loading the module (for example inside ~/.lldbinit):
  command script import /path/to/lldb_godot.py
"""

import re


class ExpressionError(Exception):
    pass


def _remove_ref(valobj):
    while True:
        derefed = valobj.deref
        if not derefed:
            return valobj
        valobj = derefed


def _is_ptr_ptr(valobj):
    ptr_count = 0
    while valobj.type.is_pointer or valobj.type.is_reference:
        valobj = valobj.deref
        ptr_count += 1
    return ptr_count >= 2


def stringify_string(valobj, internal_dict, options):
    try:
        if _is_ptr_ptr(valobj):
            return ""

        string_value = _remove_ref(valobj)
        as_char32_t_ptr = string_value.EvaluateExpression("*(const char32_t **) this")
        if as_char32_t_ptr.error and as_char32_t_ptr.error.type > 0:
            raise ExpressionError(str(as_char32_t_ptr))

        result = re.search(r'".+"$', str(as_char32_t_ptr).rstrip()).group(0)
        return result
    except Exception as e:
        print("Exception:", e)
        return ""


def stringify_variant(valobj, internal_dict, options):
    try:
        if _is_ptr_ptr(valobj):
            return ""

        variant_value = _remove_ref(valobj)
        variant_type = variant_value.EvaluateExpression("this->get_type()")
        string_value = variant_value.EvaluateExpression("new godot::String(this->stringify())")
        result = stringify_string(string_value, internal_dict, options)
        valobj.EvaluateExpression(f"delete (godot::String*) {string_value.value}")
        if variant_type.value not in ["STRING", "STRING_NAME", "NODE_PATH"]:
            result = result.removeprefix('"').removesuffix('"')
        return result
    except Exception as e:
        print("Exception:", e)
        return ""


def stringify_variant_subtype(valobj, internal_dict, options):
    try:
        if _is_ptr_ptr(valobj):
            return ""

        value = _remove_ref(valobj)
        variant_value = value.EvaluateExpression("new godot::Variant(*this)")
        result = stringify_variant(variant_value, internal_dict, options)
        valobj.EvaluateExpression(f"delete (godot::Variant*) {variant_value.value}")
        return result
    except Exception as e:
        print("Exception:", e)
        return ""


def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_string godot::String')

    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant godot::Variant')

    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::Vector2')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::Vector2i')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::Rect2')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::Rect2i')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::Vector3')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::Vector3i')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::Transform2D')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::Vector4')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::Vector4i')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::Plane')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::Quaternion')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::AABB')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::Basis')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::Transform3D')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::Projection')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::Color')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::StringName')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::NodePath')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::RID')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::ObjectID')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::Object')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::Callable')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::Signal')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::Dictionary')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::Array')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::PackedByteArray')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::PackedInt32Array')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::PackedInt64Array')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::PackedFloat32Array')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::PackedFloat64Array')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::PackedStringArray')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::PackedVector2Array')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::PackedVector3Array')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::PackedColorArray')
    debugger.HandleCommand('type summary add -F lldb_godot_cpp.stringify_variant_subtype godot::PackedVector4Array')
