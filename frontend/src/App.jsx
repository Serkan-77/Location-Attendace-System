import { useEffect, useState } from "react";
import api from "/src/api";

function App() {
  const [students, setStudents] = useState([]);
  const [sessions, setSessions] = useState([]);
  const [studentId, setStudentId] = useState("");
  const [courseId, setCourseId] = useState("");
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);

  useEffect(() => {
    fetchStudents();
    fetchActiveSessions();
  }, []);

  const fetchStudents = async () => {
    try {
      const response = await api.get("/students");
      setStudents(response.data);

      if (response.data.length > 0) {
        setStudentId(String(response.data[0].id));
      }
    } catch (error) {
      console.error("Student fetch error:", error);
    }
  };

  const fetchActiveSessions = async () => {
    try {
      const response = await api.get("/sessions/active");
      setSessions(response.data);

      if (response.data.length > 0) {
        setCourseId(String(response.data[0].course_id));
      }
    } catch (error) {
      console.error("Active session fetch error:", error);
    }
  };

  const handleSignAttendance = () => {
    if (!studentId || !courseId) {
      setResult({
        success: false,
        message: "Öğrenci veya aktif ders seçilemedi.",
      });
      return;
    }

    if (!navigator.geolocation) {
      setResult({
        success: false,
        message: "Tarayıcı konum özelliğini desteklemiyor.",
      });
      return;
    }

    setLoading(true);
    setResult(null);

    navigator.geolocation.getCurrentPosition(
      async (position) => {
        const payload = {
          student_id: Number(studentId),
          course_id: Number(courseId),
          lat: position.coords.latitude,
          lon: position.coords.longitude,
          accuracy: position.coords.accuracy,
        };

        try {
          const response = await api.post("/attendance/sign", payload);

          setResult({
            success: response.data.status === "present",
            message: response.data.message,
            status: response.data.status,
            distance_m: response.data.distance_m,
            attendance_id: response.data.attendance_id,
            accuracy: payload.accuracy,
            lat: payload.lat,
            lon: payload.lon,
          });
        } catch (error) {
          setResult({
            success: false,
            message: "İmza atılırken hata oluştu.",
          });
          console.error("Attendance sign error:", error);
        } finally {
          setLoading(false);
        }
      },
      (error) => {
        setLoading(false);
        setResult({
          success: false,
          message: "Konum alınamadı: " + error.message,
        });
      },
      {
        enableHighAccuracy: true,
        timeout: 10000,
        maximumAge: 0,
      }
    );
  };

  return (
    <div className="page">
      <div className="card">
        <h1>Location Attendance System</h1>
        <p>Student Attendance Page</p>

        <label>Student</label>
        <select value={studentId} onChange={(e) => setStudentId(e.target.value)}>
          {students.map((student) => (
            <option key={student.id} value={student.id}>
              {student.student_no} - {student.name}
            </option>
          ))}
        </select>

        <label>Active Course</label>
        <select value={courseId} onChange={(e) => setCourseId(e.target.value)}>
          {sessions.map((session) => (
            <option key={session.session_id} value={session.course_id}>
              {session.course_name}
            </option>
          ))}
        </select>

        <button
          onClick={handleSignAttendance}
          disabled={loading || !studentId || !courseId}
        >
          {loading ? "Konum Alınıyor..." : "İmza At"}
        </button>

        {result && (
          <div className={result.success ? "result success" : "result error"}>
            <strong>{result.message}</strong>

            {result && (
              <div className={result.success ? "result success" : "result error"}>
                <strong>{result.message}</strong>

                {result.status && (
                  <>
                    <br />
                    Status: {result.status}
                  </>
                )}

                {result.distance_m !== undefined && (
                  <>
                    <br />
                    Distance: {result.distance_m} m
                  </>
                )}

                {result.accuracy !== undefined && (
                  <>
                    <br />
                    Accuracy: {result.accuracy} m
                  </>
                )}

                {result.lat !== undefined && result.lon !== undefined && (
                  <>
                    <br />
                    Lat: {result.lat}
                    <br />
                    Lon: {result.lon}
                  </>
                )}

                {result.attendance_id && (
                  <>
                    <br />
                    Attendance ID: {result.attendance_id}
                  </>
                )}
              </div>
            )}
            {result.distance_m !== undefined && (
              <>
                <br />
                Distance: {result.distance_m} m
              </>
            )}

            {result.attendance_id && (
              <>
                <br />
                Attendance ID: {result.attendance_id}
              </>
            )}
          </div>
        )}
      </div>
    </div>
  );
}

export default App;