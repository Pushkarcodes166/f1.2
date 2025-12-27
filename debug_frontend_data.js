// Debug script to check frontend data flow
// Run this in browser console on TestResults page

console.log("=== DEBUGGING FRONTEND DATA FLOW ===");

// Check localStorage
const currentUser = JSON.parse(localStorage.getItem('currentUser') || 'null');
console.log("Current user:", currentUser);

if (currentUser && currentUser.id) {
    const testResults = JSON.parse(localStorage.getItem(`testResults_${currentUser.id}`) || 'null');
    console.log("Test results from localStorage:", testResults);

    if (testResults) {
        console.log("Aptitude data:", testResults.aptitude);
        console.log("Top 5 careers:", testResults.top_5_careers);

        if (testResults.top_5_careers && testResults.top_5_careers.length > 0) {
            const firstCareer = testResults.top_5_careers[0];
            console.log("First career:", firstCareer);
            console.log("First career 'why' object:", firstCareer.why);

            if (firstCareer.why) {
                console.log("✅ 'why' object exists in stored data");
                console.log("Similarity score:", firstCareer.why.similarity_score);
                console.log("Explanation:", firstCareer.why.explanation);
                console.log("Top matching aptitudes:", firstCareer.why.top_matching_aptitudes);
            } else {
                console.log("❌ 'why' object missing from stored data");
            }
        }
    } else {
        console.log("❌ No test results found in localStorage");
    }
} else {
    console.log("❌ No current user found");
}

// Test the getCareerData function logic (simulate)
function debugGetCareerData(careerName, results) {
    if (!results?.top_5_careers) return null;

    // Try exact match first
    let careerData = results.top_5_careers.find(career => career.career === careerName);
    console.log("Exact match result:", careerData);

    // If no exact match, try case-insensitive match
    if (!careerData) {
        careerData = results.top_5_careers.find(career =>
            career.career?.toLowerCase() === careerName?.toLowerCase()
        );
        console.log("Case-insensitive match result:", careerData);
    }

    // If still no match, try substring match
    if (!careerData) {
        careerData = results.top_5_careers.find(career =>
            career.career?.toLowerCase().includes(careerName?.toLowerCase()) ||
            careerName?.toLowerCase().includes(career.career?.toLowerCase())
        );
        console.log("Substring match result:", careerData);
    }

    return careerData;
}

console.log("\n=== TESTING CAREER LOOKUP LOGIC ===");
if (testResults?.top_5_careers?.length > 0) {
    const testCareerName = testResults.top_5_careers[0].career;
    console.log("Testing lookup for career:", testCareerName);
    const foundData = debugGetCareerData(testCareerName, testResults);
    console.log("Lookup result:", foundData);
}
