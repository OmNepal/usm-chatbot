// Function to toggle the chatbot window
function toggleChatbot() {
  var chatbotWindow = document.getElementById("chatbot-container");
  chatbotWindow.style.display = chatbotWindow.style.display === "none" ? "block" : "none";
}


// Function to send the user's message and get the response
function sendMessage() {
  var userMessage = document.getElementById("user-message").value;
  var chatContainer = document.getElementById("chat-window");


  if (userMessage.trim() !== "") {
      // Display user message
      var userMessageDiv = document.createElement("div");
      userMessageDiv.classList.add("user-message");
      userMessageDiv.textContent = "You: " + userMessage;
      chatContainer.appendChild(userMessageDiv);


      // Clear the input field
      document.getElementById("user-message").value = "";


      // Call the backend to get the bot's reply
      fetch('/chat', {
          method: 'POST',
          body: new URLSearchParams({
              'user_message': userMessage
          }),
          headers: {
              'Content-Type': 'application/x-www-form-urlencoded'
          }
      })
      .then(response => response.json())
      .then(data => {
          // Display bot's reply
          var botMessageDiv = document.createElement("div");
          botMessageDiv.classList.add("bot-message");
         
          // Insert the bot's reply as HTML
          botMessageDiv.innerHTML = "Seymor: " + data.response;
          chatContainer.appendChild(botMessageDiv);
      })
      .catch(error => {
          var errorDiv = document.createElement("div");
          errorDiv.classList.add("error-message");
          errorDiv.textContent = "Seymor: Error generating response";
          chatContainer.appendChild(errorDiv);
      });
  }
}


// Adding event listener to capture the "Enter" key press
document.getElementById("user-message").addEventListener("keydown", function(event) {
  if (event.key === "Enter") {
      event.preventDefault();  // Prevent the default action (new line)
      sendMessage();           // Trigger the sendMessage function
  }
});


// Adding default text to chat on window load
window.onload = function() {
  var chatContainer = document.getElementById("chat-window");


  // Create and append the default message from Seymor
  var defaultMessageDiv = document.createElement("div");
  defaultMessageDiv.classList.add("bot-message");
  defaultMessageDiv.textContent = "Seymor: Hey Golden Eagle! I am Seymor, your USM guide. How can I help you today?";
  chatContainer.appendChild(defaultMessageDiv);
};
